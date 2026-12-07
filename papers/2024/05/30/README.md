# Daily Research — 2024-05-30

**规范：** V3
**窗口：** 2024-05-29 ～ 2024-05-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T08:33:24+08:00

## 1. 结论

- 多条链路都健康时，小消息仍可能受启动和同步支配，Nezha 的小消息保留最早完成路径，大消息再用实测分片比例，并等全部结果后交付。Ch36 纳入这条约束，同时保原退化链路模型及不同资源代价。
- 长上下文 InfLLM 的增量是新增的对照和端点，已有训练外 memory 不重复计。Pensieve 使用新模型与多 GPU 做实测，旧多轮 KV 机制仍沿前版；实测 recipe、缓存表示和受测吞吐分别判。常量学习率后分支降温的结果表明训练预算可复用，但限原受测规模和损失工作点。
- 原榜 957 个唯一身份，最终按主题审阅 62 个候选，包括 46 个 New、7 个 Cross 和 9 个重要修订。其中 32 项深入、30 项标准。2 项整合 Books，60 项仅报告。整日报独立终审通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research](https://web.archive.org/web/20240529144155id_/https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API changelog](https://developers.openai.com/api/docs/changelog)、[Python 1.30.4](https://pypi.org/pypi/openai/1.30.4/json) | 已检查 | 旧研究可见目录及发布入口；精确包差分无新的 Azure 运行路径。只按已有历史覆盖。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[Release notes](https://platform.claude.com/docs/en/release-notes/overview)、[Python 分发](https://pypi.org/pypi/anthropic/json)及相邻原档索引 | 受阻 | 05-29 具名人事公告排除，Tools GA 为后到角色，当前档不完整覆盖本日研究原目录。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4–5](https://deepmind.google/research/publications/page/4/)、[DeepMind Blog p9](https://deepmind.google/blog/page/9/)、[Google Research 05 月](https://research.google/blog/2024/05/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)与 [Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes) | 已检查 | 目标日具名 ChatDirector 博文为 05-08 SIGCHI 同作者早文同机制；本日未新增训练或部署差。两篇 05-30 目录项留相邻情境。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR 可见搜索](https://ai.meta.com/global_search/?page=17)、[工程当月](https://engineering.fb.com/2024/05/)及 Llama3/Cookbook 实际窗口对象 | 受阻 | 开源仓证据截至半开窗；同期 Research 第一份可枚举捕获在后窗且旧正文未全恢复。 |
| SRC-QWEN | [官方第 7 页](https://qwenlm.github.io/page/7/)，Qwen1.5 历史主线及相邻 Qwen demo | 已检查 | Qwen-Max 05-11 相邻可见；GitHub 当前将原 Qwen1.5 导向 Qwen3 地址，时间筛结果内只有窗外角色。 |
| SRC-DEEPSEEK | [V2](https://github.com/deepseek-ai/DeepSeek-V2)、[官方 API](https://api-docs.deepseek.com/updates/)和 V2/Coder 当窗主线 | 已检查 | 实际窗口过滤主线 0／0；05-17 API 与 Lite、05-27 MoE dtype 修复均已属前窗。 |
| SRC-MOONSHOT | [Kimi Log](https://platform.kimi.com/blog/posts/changelog)、[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)及 [官站近邻索引](https://web.archive.org/web/20240528194451id_/https://www.moonshot.cn/) | 受阻 | 05-29 日志为界面、账号和支付角色。旧官站当窗索引能定位但回放只获网页壳，需同期技术目录。 |
| SRC-TENCENT-HUNYUAN | 用户整源停止；本次未请求 | 受阻 | 按用户授权重开，已识别同身份不转其它入口。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方分发说明](https://docs.z.ai/release-notes/new-released)、[CogVLM #487](https://github.com/zai-org/CogVLM/pull/487.patch)和 ChatGLM3/CogVLM2 主线 | 受阻 | 旧研究原目录未获。#487 只更新 Demo 指向与忽略项，#1245 在后一北京日。 |
| SRC-BYTEDANCE-SEED | [2024 年论文列表](https://seed.bytedance.com/en/public_papers)与 [Research](https://seed.bytedance.com/en/research)实际分页；[火山 2024 模型日志](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh) | 受阻 | 论文 47／52、技术博客 2／31。PeRFlow 目录日期无新机制，已有早版项目和论文。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)、[2024 千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 项目](https://github.com/PaddlePaddle/ERNIE/releases)、[ERNIE Bot](https://pypi.org/pypi/erniebot/json) | 已检查 | 当前历史日志没有本日条，仓与 SDK 本日查询无新合约证据。只限可见历史条。 |
| SRC-XIAOMI-MIMO | [当前研究](https://mimo.xiaomi.com/)与[首代技术报告](https://arxiv.org/abs/2505.07608v1) | 不适用 | 登记 MiMo 模型组首代见于 2025-05。 |
| SRC-MINIMAX | [中文旧分页](https://www.minimaxi.com/api/news?page=8&locale=zh)、[英文旧分页](https://www.minimax.io/api/news?page=8&locale=en)、[组织](https://github.com/MiniMax-AI)及 [Agent 技术博客](https://agent.minimax.io/docs/techblog) | 受阻 | 两语读至第 10 页为空，已见最旧日期晚于本日，日窗历史正文缺失。 |
| SRC-ARXIV | [Wednesday 原榜](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new)、完整 DataCite 两页、OAI 一页与分科入口 | 已检查 | 同期 New／Cross／Replacement 有独立结果。注册与维护日期辅助回证，不自成新候选。 |

[实际来源和日期回执](../_sources/daily-20240530/SOURCE_EVIDENCE.md) · [原榜、精确版本和代表排除](../_sources/daily-20240530/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [An LLM-Tool Compiler for Fused Parallel Function Calling](https://arxiv.org/html/2405.17438v1) | 2024-05-29 | 工具调用合组与实际并发分开计量。先生成候选可合并工具组，再衡量成功、API 往返和实际执行。 2+2+2=6 | 深入完成 | 仅报告 |
| [How to train your ViT for OOD Detection](https://arxiv.org/html/2405.17447v1) | 2024-05-29 | ViT 分布外探测不随分类线性改善。分开预训与微调超参及误检设定，检查域内精度代理。 2+2+3=7 | 深入完成 | 仅报告 |
| [Athena: Efficient Block-Wise Post-Training Quantization for Large Language Models Using Second-Order Matrix Derivative Information](https://arxiv.org/html/2405.17470v1) | 2024-05-29 | Athena 将量化近似和尾残差各自校准。用块内二阶代价选择 codebook 与补偿，同时单列 KV 表示。 2+2+2=6 | 深入完成 | 仅报告 |
| [A rationale from frequency perspective for grokking in training neural network](https://arxiv.org/html/2405.17479v1) | 2024-05-29 | 频谱变化拆开 grokking 的训练阶段。对低高频成分的观察限指定玩具与大网络初始化。 2+2+2=6 | 标准完成 | 仅报告 |
| [WASH: Train your Ensemble with Communication-Efficient Weight Shuffling, then Average](https://arxiv.org/html/2405.17517v1) | 2024-05-29 | WASH 的训练内参数交换能改变最终平均。训练独立副本时交换部分坐标，区分迭代通信与权重平均后的结果。 2+2+2=6 | 标准完成 | 仅报告 |
| [Calibrated Dataset Condensation for Faster Hyperparameter Search](https://arxiv.org/html/2405.17535v1) | 2024-05-29 | HCDC 让缩小数据可验证超参排序。对齐数据凝缩的超梯度，在搜索中区分快代理和好超参。 3+2+2=7 | 深入完成 | 仅报告 |
| [Symmetric Reinforcement Learning Loss for Robust Learning on Diverse Tasks and Model Scales](https://arxiv.org/html/2405.17618v1) | 2024-05-29 | 对称强化学习损失分出反向目标。在 A2C／PPO 优化图分别衡量正向与反向目标。 2+2+2=6 | 标准完成 | 仅报告 |
| [Generative Query Reformulation Using Ensemble Prompting, Document Fusion, and Relevance Feedback](https://arxiv.org/html/2405.17658v1) | 2024-05-29 | 检索反馈独立于检索前问句扩写。沿同一检索任务比较零反馈、融合和后置改写。 2+2+2=6 | 标准完成 | 仅报告 |
| [EgoNCE++: Do Egocentric Video-Language Models Really Understand Hand-Object Interactions?](https://arxiv.org/html/2405.17719v1) | 2024-05-29 | EgoNCE++ 分开物体匹配与动作理解。在同物体反例中检查短语动作敏感性，并区分视觉到文本和文本到视觉训练。 2+2+2=6 | 深入完成 | 仅报告 |
| [ClavaDDPM: Multi-relational Data Synthesis with Cluster-guided Diffusion Models](https://arxiv.org/html/2405.17724v1) | 2024-05-29 | ClavaDDPM 单列关系约束和表内质量。用关系簇引导条件生成，额外处理多上游键的匹配。 2+2+2=6 | 标准完成 | 仅报告 |
| [MMPareto: Boosting Multimodal Learning with Innocent Unimodal Assistance](https://arxiv.org/html/2405.17730v1) | 2024-05-29 | 多模态 Pareto 合梯度须兼顾模长。把单模态辅助梯度与联合梯度的方向冲突和噪声幅值分别处理。 2+2+2=6 | 标准完成 | 仅报告 |
| [XL3M: A Training-free Framework for LLM Length Extension Based on Segment-wise Inference](https://arxiv.org/html/2405.17755v1) | 2024-05-29 | XL3M 的训练外扩展是有选择的片段访问。分开段内处理、候选段检索及聚合，保跨段信息损失。 2+2+2=6 | 标准完成 | 仅报告 |
| [Linguistic Collapse: Neural Collapse in (Large) Language Models](https://arxiv.org/html/2405.17767v1) | 2024-05-29 | 上下文词类几何有独立观测口径。将类内方差、类间对称和输出头对齐分证。 2+2+2=6 | 标准完成 | 仅报告 |
| [Exploring Activation Patterns of Parameters in Language Models](https://arxiv.org/html/2405.17799v1) | 2024-05-29 | 参数激活共变和实际干预分别检验。定义单项激活后验域内关联和跨域剪枝。 3+2+2=7 | 深入完成 | 仅报告 |
| [The Impacts of Data, Ordering, and Intrinsic Dimensionality on Recall in Hierarchical Navigable Small Worlds](https://arxiv.org/html/2405.17813v1) | 2024-05-29 | HNSW 召回随局部维度和插入次序变化。固定索引方法也要分开采样分布、邻域维度和构建顺序。 3+2+2=7 | 深入完成 | 仅报告 |
| [Visual Anchors Are Strong Information Aggregators For Multimodal Large Language Model](https://arxiv.org/html/2405.17815v1) | 2024-05-29 | 视觉锚点先聚合再压缩供语言读取。把目标视觉 token 中聚合信号与 Anchor Former 的选择接口分开检验。 2+2+2=6 | 标准完成 | 仅报告 |
| [Don't Miss the Forest for the Trees: Attentional Vision Calibration for Large Vision Language Models](https://arxiv.org/html/2405.17820v1) | 2024-05-29 | 视觉注意校准使用独立视觉对照。对强调的区域和作者的视觉对照条件分别验输出。 2+2+2=6 | 标准完成 | 仅报告 |
| [Diffusion Model Patching via Mixture-of-Prompts](https://arxiv.org/html/2405.17825v1) | 2024-05-29 | 扩散补丁的提示混合改变增量参数路径。冻结底座，在指定任务调轻量提示侧补丁。 2+2+2=6 | 标准完成 | 仅报告 |
| [Benchmark Underestimates the Readiness of Multi-lingual Dialogue Agents](https://arxiv.org/html/2405.17840v1) | 2024-05-29 | 多语任务对话的流程是评测变量。分别检查 schema 选择、状态预测和实体规范化。 2+2+2=6 | 标准完成 | 仅报告 |
| [I-LLM: Efficient Integer-Only Inference for Fully-Quantized Low-Bit Large Language Models](https://arxiv.org/html/2405.17849v1) | 2024-05-29 | I-LLM 全整数推理将路径逐算子闭合。保量化层间尺度，分别验证整型矩阵与 softmax/norm/门控。 3+2+2=7 | 深入完成 | 仅报告 |
| [Full-Stack Allreduce on Multi-Rail Networks](https://arxiv.org/html/2405.17870v1) | 2024-05-29 | 多轨 AllReduce 按消息大小和已测链路选择。小消息保最低启动成本路径，大消息再考虑同步分片与合并。 3+3+2=8 | 深入完成 | 整合 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 带宽状态与分片](../../../../books/part-04-training-system/36-distributed-training.md#退化链路仍在线时collective-需要-bandwidth-state-schedule) |
| [MixDQ: Memory-Efficient Few-Step Text-to-Image Diffusion Models with Metric-Decoupled Mixed Precision Quantization](https://arxiv.org/html/2405.17873v1) | 2024-05-29 | MixDQ 按不同感知信号选择混合位宽。拆文本嵌入角色和图像质量指标，再做带预算的位宽分配。 2+2+2=6 | 深入完成 | 仅报告 |
| [Diffusion Rejection Sampling](https://arxiv.org/html/2405.17880v1) | 2024-05-29 | DiffRS 给扩散路径加近似接受判据。用估计的接受概率控制转移并重启，分别计采样步费和误差。 2+2+2=6 | 深入完成 | 仅报告 |
| [Long Context is Not Long at All: A Prospector of Long-Dependency Data for Large Language Models](https://arxiv.org/html/2405.17915v1) | 2024-05-29 | ProLong 把长距离证据与定长文档分开。按依赖强度、距离和特异性选段，再看训练后的检验。 2+2+2=6 | 标准完成 | 仅报告 |
| [Knowledge Circuits in Pretrained Transformers](https://arxiv.org/html/2405.17969v1) | 2024-05-29 | 事实电路的局部充分性可用干预检验。构图后查受测任务和具体依赖边。 2+2+2=6 | 深入完成 | 仅报告 |
| [VeLoRA: Memory Efficient Training using Rank-1 Sub-Token Projections](https://arxiv.org/html/2405.17991v1) | 2024-05-29 | VeLoRA 压缩反传缓存而保前向合同。存每子 token 的 rank-one 投影，受控近似重建反向所读 activation。 3+2+2=7 | 深入完成 | 仅报告 |
| [MAVIN: Multi-Action Video Generation with Diffusion Models via Transition Video Infilling](https://arxiv.org/html/2405.18003v1) | 2024-05-29 | MAVIN 将跨段过渡当有条件补帧。分开单段动作、段落连接与过渡生成。 2+2+2=6 | 标准完成 | 仅报告 |
| [Exploring Context Window of Large Language Models via Decomposed Positional Vectors](https://arxiv.org/html/2405.18009v1) | 2024-05-29 | 分解位置向量检查窗外注意。区分学习的位置成分与实际窗外权重。 2+2+2=6 | 标准完成 | 仅报告 |
| [2BP: 2-Stage Backpropagation](https://arxiv.org/html/2405.18047v1) | 2024-05-29 | 2BP 用微批拼接改变权重梯度成本。把必须按依赖传回的输入梯度与可等待后的 dW 分开，单独比较拼接。 3+2+2=7 | 深入完成 | 仅报告 |
| [HarmoDT: Harmony Multi-Task Decision Transformer for Offline Reinforcement Learning](https://arxiv.org/html/2405.18080v1) | 2024-05-29 | HarmoDT 改变同一骨干的任务参数视图。学习任务 mask，和离线数据与梯度冲突作用分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [Pipette: Automatic Fine-grained Large Language Model Training Configurator for Real-World Clusters](https://arxiv.org/html/2405.18093v1) | 2024-05-29 | Pipette 选细粒度训练并行需联合时间和峰值。分 worker 分工和模型分区，用延迟估计过滤后独立验内存。 3+2+2=7 | 深入完成 | 仅报告 |
| [4-bit Shampoo for Memory-Efficient Network Training](https://arxiv.org/html/2405.18144v1) | 2024-05-29 | 4-bit Shampoo 量化特征向量而非整块预条件矩阵。压缩带结构的优化器状态，正交修正和反算重建分账。 3+2+2=7 | 深入完成 | 仅报告 |
| [IAPT: Instruction-Aware Prompt Tuning for Large Language Models](https://arxiv.org/html/2405.18203v1) | 2024-05-29 | IAPT 由指令生成条件软提示。对比静态前缀和小模块按输入生成的前缀。 2+2+2=6 | 标准完成 | 仅报告 |
| [FinerCut: Finer-grained Interpretable Layer Pruning for Large Language Models](https://arxiv.org/html/2405.18218v1) | 2024-05-29 | FinerCut 单列注意和 FFN 子层选择。以目标表示误差比较逐子层和整层剪除。 3+2+2=7 | 深入完成 | 仅报告 |
| [MSPE: Multi-Scale Patch Embedding Prompts Vision Transformers to Any Resolution](https://arxiv.org/html/2405.18240v1) | 2024-05-29 | 输入尺寸变化要用独立 patch 表示对照。用多尺度 patch 表示与新尺寸入口做对照。 2+2+2=6 | 标准完成 | 仅报告 |
| [Faithful Logical Reasoning via Symbolic Chain-of-Thought](https://arxiv.org/html/2405.18357v1) | 2024-05-29 | SymbCoT 分开文本逻辑翻译和验证。可检查的是符号转换与验证器接收的命题。 2+2+2=6 | 标准完成 | 仅报告 |
| [Empowering Source-Free Domain Adaptation with MLLM-driven Curriculum Learning](https://arxiv.org/html/2405.18376v1) | 2024-05-29 | 目标域课程用多教师相合度选伪标签。分别验伪标签扩张、纠错和 mask。 2+2+2=6 | 标准完成 | 仅报告 |
| [OwLore: Outlier-weighed Layerwise Sampled Low-Rank Projection for Memory-Efficient LLM Fine-tuning](https://arxiv.org/html/2405.18380v1) | 2024-05-29 | OwLore 同时选择活跃层和梯度投影。分开权重统计、更新选择与优化器内存。 2+2+2=6 | 标准完成 | 仅报告 |
| [Scaling Laws and Compute-Optimal Training Beyond Fixed Training Durations](https://arxiv.org/html/2405.18392v1) | 2024-05-29 | 常量学习率训练将停止时刻和降温分账。比较尾端降温与权重平均，并明确对续跑的代价。 3+3+2=8 | 深入完成 | 仅报告 |
| [Superposed Decoding: Multiple Generations from a Single Autoregressive Inference Pass](https://arxiv.org/html/2405.18400v1) | 2024-05-29 | 叠加解码以共享前向近似多候选。将前向摊销和重建分支各自条件的损失分开。 3+2+2=7 | 深入完成 | 仅报告 |
| [Why are Visually-Grounded Language Models Bad at Image Classification?](https://arxiv.org/html/2405.18415v1) | 2024-05-29 | 视觉分类诊断拆输出解析与视觉辨别。比较输出形式、输入目标及训练数据选择。 3+2+2=7 | 深入完成 | 仅报告 |
| [ViG: Linear-complexity Visual Sequence Learning with Gated Linear Attention](https://arxiv.org/html/2405.18425v1) | 2024-05-29 | ViG 的双向 gated 状态配合视觉结构。用两向线性注意和局部通路做受测视觉实验。 2+2+2=6 | 标准完成 | 仅报告 |
| [DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention](https://arxiv.org/html/2405.18428v1) | 2024-05-29 | DiG 将 gated 线性状态用成扩散骨干。分开时间条件、空间序列化和生成质量。 2+2+2=6 | 标准完成 | 仅报告 |
| [Hamiltonian Mechanics of Feature Learning: Bottleneck Structure in Leaky ResNets](https://arxiv.org/html/2405.17573v1) | 2024-05-29 | Leaky ResNet 的收缩瓶颈有受限连续模型。用哈密顿量与谱读数区分深度初中末的表示。 2+2+2=6 | 标准完成 | 仅报告 |
| [Structured Partial Stochasticity in Bayesian Neural Networks](https://arxiv.org/html/2405.17666v1) | 2024-05-29 | 贝叶斯网络的部分随机性可减对称冗余。固定部分参数来限制置换，同时单验预测和能源。 2+2+2=6 | 标准完成 | 仅报告 |
| [Lower Bounds and Optimal Algorithms for Non-Smooth Convex Decentralized Optimization over Time-Varying Networks](https://arxiv.org/html/2405.18031v1) | 2024-05-29 | 动态图去中心优化将通信和本地步分账。分别给非光滑凸目标的下界和匹配算法条件。 3+2+2=7 | 深入完成 | 仅报告 |
| [An adaptive transfer learning perspective on classification in non-stationary environments](https://arxiv.org/html/2405.18091v1) | 2024-05-29 | 非平稳分类将先验漂移与标签边界分开。估计变换密度比，并分别给固定和时变遗憾。 2+2+2=6 | 标准完成 | 仅报告 |
| [Recurrent Natural Policy Gradient for POMDPs](https://arxiv.org/html/2405.18221v1) | 2024-05-29 | 循环 actor-critic 的记忆和可观测性需独立。用 recurrent TD 配合策略梯度，分别核有限与近似理论。 2+2+2=6 | 标准完成 | 仅报告 |
| [A Hessian-Aware Stochastic Differential Equation for Modelling SGD](https://arxiv.org/html/2405.18373v1) | 2024-05-29 | SGD 的 SDE 代理须看 Hessian 和噪声几何。展示低阶匹配不能保存所有逃逸行为，分析修正条件。 3+2+2=7 | 深入完成 | 仅报告 |
| [A Note on the Prediction-Powered Bootstrap](https://arxiv.org/html/2405.18379v1) | 2024-05-29 | 预测辅助 bootstrap 保留带真值的小样本校正。区分模型预测的量与真值点，比较区间宽和覆盖。 2+2+2=6 | 标准完成 | 仅报告 |
| [ReFIT: Relevance Feedback from a Reranker during Inference](https://arxiv.org/html/2305.11744v2) | 2024-05-29 | ReFIT v2 扩到多向量检索和新基线。保旧 reranker 反馈，新增多向量检索和检索起点的局部对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [UDPM: Upsampling Diffusion Probabilistic Models](https://arxiv.org/html/2305.16269v2) | 2024-05-29 | UDPM v2 增补跨尺度 latent swapping。保 v1 逐级上采样，增分层变量交换的可视检验。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [KOALA: Empirical Lessons Toward Memory-Efficient and Fast Diffusion Models for Text-to-Image Synthesis](https://arxiv.org/html/2312.04005v2) | 2024-05-29 | KOALA v2 增加 DiT 蒸馏的适用边界。旧 U-Net／Lightning 已有，补 DiT 导入和原资源指标的关系。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Stateful Large Language Model Serving with Pensieve](https://arxiv.org/html/2312.05516v2) | 2024-05-29 | Pensieve v2 验证新模型和多 GPU 运行对象。已有 KV 换入与逐出路线，新增明确骨干和实验对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [InfLLM: Training-Free Long-Context Extrapolation for LLMs with an Efficient Context Memory](https://arxiv.org/html/2402.04617v2) | 2024-05-29 | InfLLM v2 加独立长上下文和检索型基线。保训练外 memory 路线，增加与 Llama-1M 和独立 RAG 的工作点。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Revisiting Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning: A Benchmark](https://arxiv.org/html/2402.11592v3) | 2024-05-29 | 零阶微调 v3 补瞬时峰值与序列长度对照。分清旧 block-wise 方法和新峰值受配置的比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Self-Distillation Bridges Distribution Gap in Language Model Fine-Tuning](https://arxiv.org/html/2402.13669v2) | 2024-05-29 | SDFT v2 新跨底座及 LoRA 工作点。沿原自蒸馏机制补全参／LoRA 与模型差异。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models](https://arxiv.org/html/2404.02948v3) | 2024-05-29 | PiSSA v3 扩到理解任务。区分已有 SVD 初始化和数学任务、GLUE 上新增的读出。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [FAdam: Adam is a natural gradient optimizer using diagonal empirical Fisher information](https://arxiv.org/html/2405.12807v4) | 2024-05-29 | FAdam v4补小梯度下的 epsilon2 敏感性。把原来一个自适应 epsilon 参数拆成固定上限与梯度 RMS 的缩放。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [JSON Schema 的定向变换与有限语义承诺](https://arxiv.org/html/2405.17681v1) | 2024-05-29 | 从类型规则搜索单向转换、再生成程序，保结构可接受与业务语义的区别。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LoRA-Switch 的共用路由和增量权重切换](https://arxiv.org/html/2405.17741v1) | 2024-05-29 | 当前 token 在首个扩展线性层决定适配路径，各层撤掉上一 token 的适配并加入当前适配。 3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-TENSORRT-LLM` [Ch49 Irregular Compute 的算子契约](../../../../books/part-05-inference-system/49-tensorrt-llm.md#irregular-compute-要先归一为-gemm--epilogue-contract) |
| [示范本身作为对照奖励学习的正侧](https://arxiv.org/html/2405.17888v1) | 2024-05-29 | 比较显式奖励与现行策略自产负侧的隐式更新。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [An LLM-Tool Compiler for Fused Parallel Function Calling](https://arxiv.org/html/2405.17438v1)

[原榜 New #5](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item5)，精确版 `2405.17438v1`。§§3–4/Tables 1–2 把分组、模型一次返回多个工具以及工具实际执行区分。只采用良性信息查询的成功／费用和对照，示例规模及模型固定；更多工具返回不证明调用依赖正确、权限充分或运行真的并行。主张 05-29 New 列表公开，源著录 05-07 是提交日。 仅报告。

### [How to train your ViT for OOD Detection](https://arxiv.org/html/2405.17447v1)

[原榜 New #12](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item12)，精确版 `2405.17447v1`。§§2–4、补充 Tables 1–2 固定 OOD 人口和探测器，扫预训／微调超参并分开分类和探测结果。部分模型排序不保，需以同一异常人口重新验证阈值、分数和域内代价。 仅报告。

### [Athena: Efficient Block-Wise Post-Training Quantization for Large Language Models Using Second-Order Matrix Derivative Information](https://arxiv.org/html/2405.17470v1)

[原榜 New #33](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item33)，精确版 `2405.17470v1`。§§2.1–2.4、3 在固定工作点比较码本量化、残差低秩近似和校准优化成本。权重与缓存是不同 tensor 对象，真实低比特内核、反量化、精度和吞吐需以相同模型和负载验，不由重构误差推部署。 仅报告。

### [A rationale from frequency perspective for grokking in training neural network](https://arxiv.org/html/2405.17479v1)

[原榜 New #42](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item42)，精确版 `2405.17479v1`。§§3.2–6 非均匀傅里叶变换分开一维、奇偶和指定 MNIST 初始化。训练频谱共变仅限实际数据和假设，不能推出所有任务晚期泛化的原因或时机。 仅报告。

### [WASH: Train your Ensemble with Communication-Efficient Weight Shuffling, then Average](https://arxiv.org/html/2405.17517v1)

[原榜 New #67](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item67)，精确版 `2405.17517v1`。§§3–4 按给定网络与精度比较训练中局部参数交换、输出 ensemble 和终点权重平均。交换量、对齐程度与各副本驻留和训练时间仍有代价，不能由较准单模型推通信效率普适。 仅报告。

### [Calibrated Dataset Condensation for Faster Hyperparameter Search](https://arxiv.org/html/2405.17535v1)

[原榜 New #78](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item78)，精确版 `2405.17535v1`。§§3–5、7 让蒸馏数据服务超参选择，对比凝缩、代理及搜索。对齐局部可微工作点，在定义好的连续扩展空间计算。数据准备、梯度估计及算力纳入总费，排序不直接转移至别的骨干和搜索空间。 仅报告。

### [Symmetric Reinforcement Learning Loss for Robust Learning on Diverse Tasks and Model Scales](https://arxiv.org/html/2405.17618v1)

[原榜 New #108](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item108)，精确版 `2405.17618v1`。§§3.2–4.3、5.1–5.3 在良性控制和有限偏好设置对称化目标。实际结果依赖旧策略、奖励和更新权重。损失项影响局部梯度，样本外任务与稳定性需重验。 仅报告。

### [Generative Query Reformulation Using Ensemble Prompting, Document Fusion, and Relevance Feedback](https://arxiv.org/html/2405.17658v1)

[原榜 New #128](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item128)，精确版 `2405.17658v1`。§§3–5 分开检索前生成与拿文档后生成，在 BM25 和神经重排路径比较。反馈污染、模型和 token 使用随路线变，排序改善独立于检索延迟、答案质量及引用真实性。 仅报告。

### [EgoNCE++: Do Egocentric Video-Language Models Really Understand Hand-Object Interactions?](https://arxiv.org/html/2405.17719v1)

[原榜 New #162](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item162)，精确版 `2405.17719v1`。§§3、4.1–4.2.3、5.2–5.3 指定良性手物交互人口，固定对象对比动作差异，拆不对称训练目标及原基准。观测片段难度、合成对照、标签和采样受限，不推人类行为识别或环境控制。 仅报告。

### [ClavaDDPM: Multi-relational Data Synthesis with Cluster-guided Diffusion Models](https://arxiv.org/html/2405.17724v1)

[原榜 New #165](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item165)，精确版 `2405.17724v1`。§§4.1–4.3.3、5.1–5.3 比较两表及多表的关系簇、生成和匹配。保父子键可连、联合统计和下游效用分账。实验随关系图和聚类成本变化，连接合规不认证隐私。 仅报告。

### [MMPareto: Boosting Multimodal Learning with Innocent Unimodal Assistance](https://arxiv.org/html/2405.17730v1)

[原榜 New #169](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item169)，精确版 `2405.17730v1`。§§3.2–3.4、4 在作者假设下对模态损失和下降方向合成，额外校正幅值；同样能下降的代理不保证泛化，受固定数据、模型分支和权重影响。各路计算和辅助标签必须计费。 仅报告。

### [XL3M: A Training-free Framework for LLM Length Extension Based on Segment-wise Inference](https://arxiv.org/html/2405.17755v1)

[原榜 New #183](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item183)，精确版 `2405.17755v1`。§§3.1–3.2、4 将长输入分片，并在候选集合中选择和组合。检索错过关键片段、证据分散、计算多次模型调用各自影响有效长度。有限任务表不能当完整长上下文注意力等价。 仅报告。

### [Linguistic Collapse: Neural Collapse in (Large) Language Models](https://arxiv.org/html/2405.17767v1)

[原榜 New #190](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item190)，精确版 `2405.17767v1`。§§3.1–3.6、4 固定 tokenizer 及上下文抽样估计不同代理。词频使样本人口不同，读数相关性不等训练造成的唯一几何或语义确认。 仅报告。

### [Exploring Activation Patterns of Parameters in Language Models](https://arxiv.org/html/2405.17799v1)

[原榜 New #209](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item209)，精确版 `2405.17799v1`。§§3.1–3.4、4–5 比较同／异域 activation pattern 并对受测模型做局部剪枝与干预。代理、采样、阈值和算子粒度互相依赖。有限干预效果不确定整体网络唯一因果位置。 仅报告。

### [The Impacts of Data, Ordering, and Intrinsic Dimensionality on Recall in Hierarchical Navigable Small Worlds](https://arxiv.org/html/2405.17813v1)

[原榜 New #215](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item215)，精确版 `2405.17813v1`。§§4–5.3 对照合成向量、公开检索 embedding 与实际数据，查看插入顺序及局部 intrinsic dimension 对 recall 的影响。总维数与局部估计不同；索引构建历史、种子、参数和查询预算变化要复测，不保证新数据上固定质量。 仅报告。

### [Visual Anchors Are Strong Information Aggregators For Multimodal Large Language Model](https://arxiv.org/html/2405.17815v1)

[原榜 New #217](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item217)，精确版 `2405.17815v1`。§§3.1–3.3、4.1–4.3 让少量锚点从视觉网格抽取和聚合，再量化模型接入时的视觉表现。筛选、附加层、实际输入过短可能丢局部目标；简化 token 路径须另看真实开销及复杂图例。 仅报告。

### [Don't Miss the Forest for the Trees: Attentional Vision Calibration for Large Vision Language Models](https://arxiv.org/html/2405.17820v1)

[原榜 New #221](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item221)，精确版 `2405.17820v1`。§§3.1–3.2、4.1–4.3 由注意分配导出局部对照，再调输出分数。受测问答和对象幻觉依赖 backbone 和阈值，注意强度不作对象真值，额外推理计费。 仅报告。

### [Diffusion Model Patching via Mixture-of-Prompts](https://arxiv.org/html/2405.17825v1)

[原榜 New #225](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item225)，精确版 `2405.17825v1`。§§3.1–3.2、4.1–4.3 比较基底、单路和混合提示。图像人口、prompt 条件、训练预算须配对。轻量参数仍计路由和退化，冻结基座不保生成分布相同。 仅报告。

### [Benchmark Underestimates the Readiness of Multi-lingual Dialogue Agents](https://arxiv.org/html/2405.17840v1)

[原榜 New #234](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item234)，精确版 `2405.17840v1`。§§3–5、4.1.1–4.1.3 定义受测子任务和解析，比较由于示例、schema 与输入更改产生的性能差。变化不能都归到模型，实体规范化和真实交互结果须分开。 仅报告。

### [I-LLM: Efficient Integer-Only Inference for Fully-Quantized Low-Bit Large Language Models](https://arxiv.org/html/2405.17849v1)

[原榜 New #240](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item240)，精确版 `2405.17849v1`。§§3.2–3.4.2、4 区分 block 重构、动态整数乘法和非线性近似。分支的数据类型语义、端到端实现与内核调度要共同核验；仅用原受测模型/质量、作者路径和硬件，不把整数图当任意部署有核心提速。 仅报告。

### [Full-Stack Allreduce on Multi-Rail Networks](https://arxiv.org/html/2405.17870v1)

[原榜 New #245](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item245)，精确版 `2405.17870v1`。§§IV.B–IV.C/Eqs.1–2、V.B–V.C/Figs.5–8 让各 rail 有独立 context、按测得延迟选择大小阈值和分配比例，在统一结果缓冲对完整性等候。小消息、混合 transport 争用可退步；Gloo CPU 微基准和少节点 AlexNet/VGG-11 独立于 GPU 归约、较大集群和训练语义。正文留同构对称分片与异构实测的分路。 整合 `TRAIN-DISTRIBUTED-TRAINING` [Ch36 带宽状态与分片](../../../../books/part-04-training-system/36-distributed-training.md#退化链路仍在线时collective-需要-bandwidth-state-schedule)。

### [MixDQ: Memory-Efficient Few-Step Text-to-Image Diffusion Models with Metric-Decoupled Mixed Precision Quantization](https://arxiv.org/html/2405.17873v1)

[原榜 New #248](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item248)，精确版 `2405.17873v1`。§§3.1–3.3、4.2–4.3、5.1–5.2 分开首标记与非首嵌入、受控 diffusion 工作点和位宽约束。指标的空间、文本一致与输出资源不能相互替代，真实低位加速取决于采样器、硬件和量化内核。 仅报告。

### [Diffusion Rejection Sampling](https://arxiv.org/html/2405.17880v1)

[原榜 New #254](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item254)，精确版 `2405.17880v1`。§§3.1–3.5、4.2–4.4 将理论接受率、估计器和重启逻辑分开。在原图像 benchmark 的特定 sampler/蒸馏设置，质量和计算可共同比较；无完美 density ratio 时不能称任意任务得到精确目标。 仅报告。

### [Long Context is Not Long at All: A Prospector of Long-Dependency Data for Large Language Models](https://arxiv.org/html/2405.17915v1)

[原榜 New #274](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item274)，精确版 `2405.17915v1`。§§3.1–3.5、4 比较同语料不同的长依赖挑选，代理测量目标信息在远处是否可用，不能证明模型确实读取全部信息。数据策略的打分费用、token 量和任务人口分别报告。 仅报告。

### [Knowledge Circuits in Pretrained Transformers](https://arxiv.org/html/2405.17969v1)

[原榜 New #305](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item305)，精确版 `2405.17969v1`。§§2.2、3.1–3.3、4–6 的图构造、测试和干预基于选定 factual recall 等人口。限定可保输出的子图和基础分布，不推为唯一事实存储、全模型规律或真实世界知识验证。 仅报告。

### [VeLoRA: Memory Efficient Training using Rank-1 Sub-Token Projections](https://arxiv.org/html/2405.17991v1)

[原榜 New #316](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item316)，精确版 `2405.17991v1`。§§3.1–3.2、4.1–4.3 把前向全量使用与需保留到反向的状态分开，固定 rank-one 基底并对比近似、内存和训练结果。它和仅训练低秩更新的 LoRA 作用对象不同，须核梯度偏差、dtype 以及长程收敛，不能由节省部分缓存推整卡容量。 仅报告。

### [MAVIN: Multi-Action Video Generation with Diffusion Models via Transition Video Infilling](https://arxiv.org/html/2405.18003v1)

[原榜 New #322](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item322)，精确版 `2405.18003v1`。§§3.2–3.3、4.1–4.3 用相邻段及视频扩散补过渡，按实际动作、场景和长度比较。平滑不代替动作或身份一致，额外生成开销单列。 仅报告。

### [Exploring Context Window of Large Language Models via Decomposed Positional Vectors](https://arxiv.org/html/2405.18009v1)

[原榜 New #324](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item324)，精确版 `2405.18009v1`。§§3.1–3.3 比较完整／局部窗口中位置分解、训练窗和超窗趋势。注意权重可解释不等可用远程召回，扩窗需配对任务和率先丢失的信息。 仅报告。

### [2BP: 2-Stage Backpropagation](https://arxiv.org/html/2405.18047v1)

[原榜 New #348](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item348)，精确版 `2405.18047v1`。§§3.1–3.2/Fig.2、4.2、4.4/Table 3 在若干调度下延迟 dW 并将相应激活、输出导数沿 batch 拼接，变成较大算子；需要反传再用的数据留更久，拼接复制成本和模型特定结果不能与理论等时 bubble 混算。手写反传、随机数据和 A100／互连合同有限。与 Ch38 的 F/B/W 周期不重复落书。 仅报告。

### [HarmoDT: Harmony Multi-Task Decision Transformer for Offline Reinforcement Learning](https://arxiv.org/html/2405.18080v1)

[原榜 New #368](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item368)，精确版 `2405.18080v1`。§§3.1–4.2、5.1–5.3 比较共享参数、任务子空间和离线训练。测试任务身份、资源以及实际成绩单列。良性模拟不说明真实行动稳定或安全。 仅报告。

### [Pipette: Automatic Fine-grained Large Language Model Training Configurator for Real-World Clusters](https://arxiv.org/html/2405.18093v1)

[原榜 New #374](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item374)，精确版 `2405.18093v1`。§§IV–VII 用样例 profile 和模型构建候选 3D 分区，保异构 worker 的计算、同步和峰值存活数据。估时和容量预测可能在 layer/workload 变化时失准，寻找快配置的额外成本按部署计算，不能把样本改善作为普遍规划最优。 仅报告。

### [4-bit Shampoo for Memory-Efficient Network Training](https://arxiv.org/html/2405.18144v1)

[原榜 New #397](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item397)，精确版 `2405.18144v1`。§§3.1–3.4、4–5 固定矩阵优化与视觉训练设置，对比直接压预条件器与压其特征向量再修正正交性。特征值、向量、临时态和反矩阵根无法由 4-bit 总括；效率须实测分解、恢复和 optimizer 整步误差，正文版本不挪正式论文后增数据。 仅报告。

### [IAPT: Instruction-Aware Prompt Tuning for Large Language Models](https://arxiv.org/html/2405.18203v1)

[原榜 New #426](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item426)，精确版 `2405.18203v1`。§§3.2–3.6、4 区分 pooler、非线性和跨层共享。固定作者任务与骨干和其他 PEFT 比较，生成器成本、有效前缀长度和 KV 复用须各自验。 仅报告。

### [FinerCut: Finer-grained Interpretable Layer Pruning for Large Language Models](https://arxiv.org/html/2405.18218v1)

[原榜 New #436](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item436)，精确版 `2405.18218v1`。§§3.2–3.4、4.2–4.4 以校准样本和度量迭代选择 MHA 或 FFN 删除。保留比例、实际质量、结构和 decode 性能不能互代，编译与 kernel 另验。 仅报告。

### [MSPE: Multi-Scale Patch Embedding Prompts Vision Transformers to Any Resolution](https://arxiv.org/html/2405.18240v1)

[原榜 New #443](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item443)，精确版 `2405.18240v1`。§§2.2–3.3、4.1–4.4 对输入重采样和学习式多尺度表示在分类、分割和检测比较。token 数、补丁尺寸、位置匹配共变，不能外推任意尺寸或自动满足成本预算。 仅报告。

### [Faithful Logical Reasoning via Symbolic Chain-of-Thought](https://arxiv.org/html/2405.18357v1)

[原榜 New #493](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item493)，精确版 `2405.18357v1`。§§3.1–3.3、4.2–4.3、5.1–5.3 有限逻辑集比较语言、混合符号和消融。遵循已翻译规则不能保证原文忠实。翻译、可解性、验证和多次调用资源各有边界。 仅报告。

### [Empowering Source-Free Domain Adaptation with MLLM-driven Curriculum Learning](https://arxiv.org/html/2405.18376v1)

[原榜 New #503](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item503)，精确版 `2405.18376v1`。§§3.1–3.3.3、4 按相合度分组并逐步扩展。实测限作者选择的目标域及 MLLM，模型误差可共因，一致和增样本不自动提供真值和迁移。 仅报告。

### [OwLore: Outlier-weighed Layerwise Sampled Low-Rank Projection for Memory-Efficient LLM Fine-tuning](https://arxiv.org/html/2405.18380v1)

[原榜 New #506](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item506)，精确版 `2405.18380v1`。§§3.1–3.3、4.2–4.4 比较 LISA 层抽样、投影和权重选择。内存峰值、损失及质量须按实际骨干、rank 和层人口测，统计相关不证独有语义。 仅报告。

### [Scaling Laws and Compute-Optimal Training Beyond Fixed Training Durations](https://arxiv.org/html/2405.18392v1)

[原榜 New #512](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item512)，精确版 `2405.18392v1`。§§2–6 在至多 360M 参数、10B token 的原实验内比较固定时长的余弦计划与常量后再分支降温，并比较 SWA／SFO。降温长度、LR、工作点改变拟合与可复用条件，不能推任意停止时刻或普遍尺度律。 仅报告。

### [Superposed Decoding: Multiple Generations from a Single Autoregressive Inference Pass](https://arxiv.org/html/2405.18400v1)

[原榜 New #516](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item516)，精确版 `2405.18400v1`。§§3.1–3.3、4.1–4.4、5 用 token 叠加和 n-gram 插值近似多个输出。受测模型和工作点才有延迟、事实性与人评共同比较，非线性网络不等逐候选前向的加法或 beam 精确替代。 仅报告。

### [Why are Visually-Grounded Language Models Bad at Image Classification?](https://arxiv.org/html/2405.18415v1)

[原榜 New #522](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item522)，精确版 `2405.18415v1`。§§2.1–2.4、3.1–3.3、4.1–4.3 直接看分类、推理协议和 ImageNetQA 附加监督。答案对齐和视觉辨别分开计，训练分布增益不泛到开放任务，多次调用成本与人群须配对。 仅报告。

### [ViG: Linear-complexity Visual Sequence Learning with Gated Linear Attention](https://arxiv.org/html/2405.18425v1)

[原榜 New #527](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item527)，精确版 `2405.18425v1`。§§4.2–4.4、5.1–5.4 分图像分类、检测和分割，比较布局、实现与分辨率。复杂度阶数与真实 GPU 效率分开，依赖序列布局和骨干。与 DiG 的扩散任务分开。 仅报告。

### [DiG: Scalable and Efficient Diffusion Models with Gated Linear Attention](https://arxiv.org/html/2405.18428v1)

[原榜 New #529](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item529)，精确版 `2405.18428v1`。§§3.2–3.5、4.1–4.3 在同一图像扩散目标查看带门状态、大小和有限比较。架构和空间位置条件共变，训练量与工具实现需配对，不能外推其他采样器。 仅报告。

### [Hamiltonian Mechanics of Feature Learning: Bottleneck Structure in Leaky ResNets](https://arxiv.org/html/2405.17573v1)

[原榜 Cross #543](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item543)，精确版 `2405.17573v1`。§§1.3–2.1、3/Figs.1–2 的连续动力学和离散玩具网络以已知低秩 target 检查近似不变量、两端变化及步长。有效深度、非线性与正则条件必要，合成 rank 不决定真实网络应剪宽度。 仅报告。

### [Structured Partial Stochasticity in Bayesian Neural Networks](https://arxiv.org/html/2405.17666v1)

[原榜 Cross #547](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item547)，精确版 `2405.17666v1`。§§2.1、3.1–3.3、5.1–5.2 用结构化参数部分固定和剪枝比较。玩具回归与受测能效分别计，不把较小后验等同原随机分布，重新核不确定性和覆盖。 仅报告。

### [Lower Bounds and Optimal Algorithms for Non-Smooth Convex Decentralized Optimization over Time-Varying Networks](https://arxiv.org/html/2405.18031v1)

[原榜 Cross #562](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item562)，精确版 `2405.18031v1`。§§2.1–3.3/Tables 1–2、4.1–4.3 划清时变网络、计算 oracle 和邻接可通信的模型。最优阶数以假设和已给网络信息为界，真实 GPU 拥堵、动态成员故障和数据非 IID 不能沿用。 仅报告。

### [An adaptive transfer learning perspective on classification in non-stationary environments](https://arxiv.org/html/2405.18091v1)

[原榜 Cross #566](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item566)，精确版 `2405.18091v1`。§§2–3.2、4–6 约束可转移标签分布、数据到达和漂移强度，分开固定误差与动态累计。任意概念漂移和反馈延迟不在该已证人口。 仅报告。

### [Recurrent Natural Policy Gradient for POMDPs](https://arxiv.org/html/2405.18221v1)

[原榜 Cross #572](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item572)，精确版 `2405.18221v1`。§§2–6、Figs.2–3 限部分可观测马尔可夫过程、对角 RNN 的极限和例示模拟。轨迹依赖、结构与探索会影响估计，结果不扩展至任意离线输入或现实动作保证。 仅报告。

### [A Hessian-Aware Stochastic Differential Equation for Modelling SGD](https://arxiv.org/html/2405.18373v1)

[原榜 Cross #585](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item585)，精确版 `2405.18373v1`。§§3.1–3.3、4–5/Figs.1–2 对选择的小步长、目标及噪声给弱误差和 Hessian 依赖，二次函数和失败例为代理校准。连续过程的极限不认证有限步深网训练或实际收敛。 仅报告。

### [A Note on the Prediction-Powered Bootstrap](https://arxiv.org/html/2405.18379v1)

[原榜 Cross #586](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item586)，精确版 `2405.18379v1`。§§2–4.2/Fig.1 保预测函数固定的校正、power-tuned 与交叉扩展分开。只读合成／良性观测统计和覆盖条件，生成相关时需复核交换性，较窄区间不等每个实例可信。 仅报告。

### [ReFIT: Relevance Feedback from a Reranker during Inference](https://arxiv.org/html/2305.11744v2)

[原榜 Replacement #626](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item626)，精确版 `2305.11744v2`。v1 §§2–3 已有在线对查询向量蒸馏及中英文、跨语和视频评测。v2 §§5.4、6.1、6.4–6.6/Tables 6–9 新对照 TouR、ColBERTv2、多轮及初始阳性稀少边界。多向量分数和额外 rerank/更新延迟需分别核，不能由 recall 改善推总复杂度。 [前版](https://arxiv.org/html/2305.11744v1)。 仅报告。

### [UDPM: Upsampling Diffusion Probabilistic Models](https://arxiv.org/html/2305.16269v2)

[原榜 Replacement #628](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item628)，精确版 `2305.16269v2`。v1 §3 和 App.C 已有 3 步生成、插值与扰动。v2 App.C.3/Fig.10 只增跨尺度交换的受限示例及其可视约束，App.D 的 FFHQ／AFHQv2 FID 与另一路采样器步数各自列。不能从几个输出认定语义完全可分或任意背景保留。 [前版](https://arxiv.org/html/2305.16269v1)。 仅报告。

### [KOALA: Empirical Lessons Toward Memory-Efficient and Fast Diffusion Models for Text-to-Image Synthesis](https://arxiv.org/html/2312.04005v2)

[原榜 Replacement #687](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item687)，精确版 `2312.04005v2`。v1 §§3–5 包含 U-Net 教师及 KOALA-Turbo/Lightning。v2 新的 DiT 组和 App.A.4 对齐 512×512 PixArt‑Σ 教师及缩小学生去噪骨干，作者配方和训练流量与 SDXL 表单列。受测内存、速度和感知指标不作另骨干替换的直接保证。 [前版](https://arxiv.org/html/2312.04005v1)。 仅报告。

### [Stateful Large Language Model Serving with Pensieve](https://arxiv.org/html/2312.05516v2)

[原榜 Replacement #689](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item689)，精确版 `2312.05516v2`。v1 §§4–5 和原 Fig.8 已有多轮状态、预取、逐出、CPU 内存和按 GPT‑3 配置观察。v2 §§5.1–5.4/Table 1/Figs.10–15 的 OPT/Llama 2、四 GPU、高模型并行，以及实测反应时间保独立。改 GQA 头数和缓存布局能改比较，不能把论文吞吐归成单一调度总收益。 [前版](https://arxiv.org/html/2312.05516v1)。 仅报告。

### [InfLLM: Training-Free Long-Context Extrapolation for LLMs with an Efficient Context Memory](https://arxiv.org/html/2402.04617v2)

[原榜 Replacement #737](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item737)，精确版 `2402.04617v2`。v1 §§3–4 已有训练外 memory、Yarn/LongChat 等继续训练比较。v2 §4.4/Table 2 新给 Llama-1M 强控制，§4.5/Table 3 与 RAG 及 App.C.2/Table 5 LongBench 端点是新增评估。不同基座、候选和算力均影响结果，不推相同每题成本或精确全注意力。 [前版](https://arxiv.org/html/2402.04617v1)。 仅报告。

### [Revisiting Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning: A Benchmark](https://arxiv.org/html/2402.11592v3)

[原榜 Replacement #761](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item761)，精确版 `2402.11592v3`。v2 §5/Table 5 已有 ZO-SGD-Block，旧峰值表和混合 ZO/FO 保前史。v3 §4.3/Table 5、Fig.3 增加瞬时峰值拆分与长序列扫描，同有效 batch 对照受 dtype/全参数设置约束。峰值、小批和实际时间不共用分母，不把新图称为 block-wise 首证。 [前版](https://arxiv.org/html/2402.11592v2)。 仅报告。

### [Self-Distillation Bridges Distribution Gap in Language Model Fine-Tuning](https://arxiv.org/html/2402.13669v2)

[原榜 Replacement #769](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item769)，精确版 `2402.13669v2`。v1 §§4–6 已有从同模型增强指令、Llama-2-7B 测试和模板消融。v2 §5.3/Table 5 新增 Llama‑2‑13B、Llama‑3‑8B 的 LoRA，分开与 7B 全量更新。验证范围限实际任务与生成成本、基座不同的收益不直接归于 LoRA。 [前版](https://arxiv.org/html/2402.13669v1)。 仅报告。

### [PiSSA: Principal Singular Values and Singular Vectors Adaptation of Large Language Models](https://arxiv.org/html/2404.02948v3)

[原榜 Replacement #800](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item800)，精确版 `2404.02948v3`。v2 经数学／代码等生成对照和量化，不重评这些。v3 §5.1/Table 2/App.I 增 RoBERTa 等理解任务、§5.2/App.H 的较大数据及多轮对照。不同任务 tokenizer、head 与训练预算不可平移，量化误差也不是 NLU accuracy 的代理。 [前版](https://arxiv.org/html/2404.02948v2)。 仅报告。

### [FAdam: Adam is a natural gradient optimizer using diagonal empirical Fisher information](https://arxiv.org/html/2405.12807v4)

[原榜 Replacement #845](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item845)，精确版 `2405.12807v4`。v3 算法以同一个 epsilon 缩放 RMS 并设上限。v4 Alg.1/App.B.3 以两个独立参数设置上限和小梯度速率，App.C.1.3 增 epsilon2 扫描，App.B.6 增受限证明。不同模型的最适值依赖尺度、精度和 clipping，局部扫描与 Adam 在任意任务不当然可换。 [前版](https://arxiv.org/html/2405.12807v3)。 仅报告。

### [JSON Schema 的定向变换与有限语义承诺](https://arxiv.org/html/2405.17681v1)

[原榜 New #140](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item140)，精确 `2405.17681v1`。§§2.2、3.1–3.4、4–5 让受支持的 schema 经确定性重写规则寻找前后路径，栈式中间表示据此生成 JavaScript。路径选择受规则优先顺序，不是从样本学得语义；前后通过 schema 不能说明任意字段就是同一业务事实。实证为小型 Rust 单测和端到端场景，适用 schema 的 required、additional properties 和部分未实现重写均限制；不认证开放 schema 迁移。 仅报告。

### [LoRA-Switch 的共用路由和增量权重切换](https://arxiv.org/html/2405.17741v1)

[原榜 New #177](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item177)，精确 `2405.17741v1`。§§3.2–3.4/Eqs.2、8/Fig.2、§§4.1、4.3–4.4/Tables 4、7。每 token 只在第一个扩展线性层选 top-2，沿用到各适配层；解码将已融合的旧权重作为下一轮状态，扣除上一轮完整适配贡献再加入新贡献，以分组 GEMM 降低发布与写回开销。Eq.9 拼接式中旧项两因子同时取负，与 Eq.8 的净减号矛盾，不把该写法当作可执行公式。作者 LLaMA2-7B 的 ShareGPT 时延/显存用单 A100-80GiB，训练和任务结果另计；原精度、有限步权重往返及不同请求的可写状态隔离需另验。 整合 `INFER-TENSORRT-LLM` [Ch49 Irregular Compute 的算子契约](../../../../books/part-05-inference-system/49-tensorrt-llm.md#irregular-compute-要先归一为-gemm--epilogue-contract)。

### [示范本身作为对照奖励学习的正侧](https://arxiv.org/html/2405.17888v1)

[原榜 New #258](https://web.archive.org/web/20240529051944id_/https://arxiv.org/list/cs/new#item258)，精确 `2405.17888v1`。§§3.1–3.2/Algorithms 1–2/Table 1 与 §5/Tables 2–3。显式 RFT 用示范与当前策略采样对照估 reward 后重算策略；IRFT 用相对于参考策略的 log-probability 形式吸收该奖励，再对照当前模型生成与示范。Table 1 是无状态三动作构造，用以检验纯 SFT 对未见选项份额的影响；实测 Pythia/Zephyr、SPIN 比较与自采样开销分别读取。正侧为原示范，不能从模型自身负侧当人类独立偏好或通用可泛化。 仅报告。

## 5. 缺口与下一步

- 本窗终态保留项。Anthropic Research、Meta FAIR、Kimi、智谱和 MiniMax 的现有历史入口未覆盖目标日完整技术目录。若有目标日可读官方目录或已绑定日期的同期技术正文，仅重开受影响身份。Seed 与返回总计差的 5 篇论文和 29 篇博客需相应日期的原目录，站点索引数量与实际内容分开。
- 腾讯混元全源及可识别同身份按授权停止。只有恢复用户授权或提供准许处理的具体原件才重开。已知挑战验证身份也保持停止，无路径替代。各项都是终态保留项，不用于正面证据、Books 或无遗漏断言。
- 窗外实际交接。05-30 北京时间早先 Anthropic Research 索引、Meta Research 捕获与 Cookbook 主线合并、智谱 #1245 的开启和合并，分别授权在下一日按具体表现处理。这些日期不改变本窗。
- 运行时边界。Nezha 仅有 Gloo CPU 基准与指定小训练设置。本文未复现 GPU 归约、通信协议、各提交、近期服务，也未由新版的设计结果外推性能或安全结果。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

- `/root` 首批校准了 17 个已核主题 New、代表性原榜排除与机构实际日期的取用范围。整日作者已对正项定点读原精确版，重要修订逐一读前版与新版；晚补原榜 New #140/#177/#258 使用各自原版本，复核了同测条件以及 LoRA-Switch 公式符号的边界。同日材料均在原榜或精确工件内回查。
- Ch36 `TRAIN-DISTRIBUTED-TRAINING` 的 Nezha 来源、原段落及实际一段写入已分别独立核过。写前 `54a93d4962aede2f078d8da8f5f4a032fd2e07c95ba8d2a08e16d8780d8f6301`，写后 `2cee218f01923b2e2e61a0ce55abec046e2a806d758723160f4a515a39517723`，索引 `76918289ed2c663b33dadd083e9b39e02bdd8ceb` 未改。独立写后实际看盘比对通过，原 OptCC 与后继 Overlap 内容仍在。
- Ch49 `INFER-TENSORRT-LLM` 的 LoRA-Switch 待验边界由 /root 独立复核写前与实际写后。实盘只新增一段，写前 `c252e4acf36736bbdc4d1fe9744cd756a3c94e6b9d9ae822f4d83b59d5a1576d`，写后 `03f4f3c55aa84b0d11a83ba5c19534595730f23db170b10ddf43a07408221f75`，索引 `5310537d9e5b5b04ed2c86ec4cd509843ee5edc5` 原样。保 PDL 与后继低精度两段。
- 作者运行 V3、3 份 Markdown 的 10 个相对链接／锚点、日期窗口回归测试和 Git 工作区／暂存区空白检查，均通过。
- 整日独立复读两份正档 `98f6675d6839…`，各按正文内标 Wednesday 复算 532 New、58 Cross、367 Replacement，共 957 唯一身份。候选 62 对及各深度配额从文件复算，采用的 46/7/9 各有对应公告原项。对读新增 #140/#177/#258、Pensieve 和 InfLLM 的前后版关键实验，与工具/机构原时钟、代表性排除分开验。N177 的算法符号疑点不作为 Books 的正向公式，Ch49 仅采用式 8 的更新及请求隔离、数值回归条件。日期和缺档条件按 §5 限定。V3、本地链接及 Git 双空白检查通过。
