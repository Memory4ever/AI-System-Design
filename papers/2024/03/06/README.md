# Daily Research — 2024-03-06

**规范：** V3
**窗口：** 2024-03-05 ～ 2024-03-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T07:10:30+08:00

## 1. 结论

本窗的三个推理设计差额值得分开看：Sarathi-Serve 用每轮 token budget 保住在途 Decode 的执行资格，DéjàVu 把同一套 KV 流式搬运用在不同的所有权和恢复边界，端侧几项工作则分别改变权重的存储字节、设备之间的计算分工和 CPU 向量指令路径。它们不提供可直接合并的加速数字。

本窗在主题筛选后保留并审阅 **41 个材料家族**，36 项标准、5 项深入，其中 2 项是重要修订而非新论文。llama.cpp 确认同窗合并了随机推测采样和 embedding API/执行合同变更，但不把代码合并当成生产正确性证明。SD3 的官方技术披露也在本窗；其中最具体的部署边界是省掉 T5 不等价于保住文字渲染质量。未改已有候选日期，Books 无需改动。Seed 目录差额及用户暂停范围见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research / Milestone 及官方域约 03-03～03-07 模型/训练/系统原件定位；Sora 技术正文在 02-15 | 已检查 | 当前首页不是当年全量 |
| SRC-ANTHROPIC | Research、Newsroom 的 03-04～03-06 模型段，Claude 3 官方公告日为 03-04 | 已检查 | 不把转述日期当首发 |
| SRC-GOOGLE-AI | DeepMind Blog p9、Google Research 3 月博客和 2024 Publications 主题切片，核 03-07 Social Learning 及 03-13 SIMA | 已检查 | 目录日不是独立材料的首发证据 |
| SRC-META-AI | FAIR Research、Meta AI Blog p8 的 02～03 月段和相邻原文 | 已检查 | 仅覆盖有界官方历史切片 |
| SRC-QWEN | Blog p8/p9，02-04 Qwen1.5 至 03-28 Qwen1.5-MoE | 已检查 | 无具名窗内增量 |
| SRC-DEEPSEEK | 官网、API 历史以及 DeepSeek-LLM/MoE/Math 作者项目定点 | 已检查 | News 429，用官方项目和记录恢复具名家族；不宣称早期全量 |
| SRC-MOONSHOT | Kimi 技术博客、changelog、组织项目与 03-03～03-07 长上下文/模型定点补检 | 已检查 | 现行平台可见目录不是早期全量 |
| SRC-TENCENT-HUNYUAN | 按用户暂停，不访问官方页或等价、不可分割旁证 | 受阻 | 明确恢复前不重开，见 §5 |
| SRC-ZAI | 先查官方 Research，再核里程碑、GLM-4 项目和发布说明 | 已检查 | 只覆盖可回指的官方技术材料 |
| SRC-BYTEDANCE-SEED | Research / Public Papers 和组织；2024 论文、博客 API 实际终页均已走到，用 `x-tt-locale: US` 恢复 47/52 篇和 2/31 条可见记录 | 受阻 | 可见的目录日期无本窗，差额不可据此归零，见 §5 |
| SRC-BAIDU-ERNIE | 技术博客、官方 ERNIE 仓库、百度原发 ERNIE 4.0 新闻稿 | 已检查 | 后期博客/工具链不代替 2024 完整历史 |
| SRC-XIAOMI-MIMO | 官网、XiaomiMiMo/MiMo 首代项目和技术报告，首代为 2025 年 | 不适用 | 本窗该系列未上线 |
| SRC-MINIMAX | 中英文及 Agent 博客、MiniMax-01 作者项目、官方 abab6.5 发布（04-17） | 已检查 | 有界早期历史检索 |
| SRC-ARXIV | [官方榜归档](https://web.archive.org/web/20240305140344id_/https://arxiv.org/list/cs/new)正文公告 03-05，#1–1342 单页；12 类×主线主题及定点 revision 核查 | 已检查 | 原始 756 New / 90 Cross / 496 Replace 不是候选或广义全量 |
| SRC-LLAMA-CPP | 当窗主分支、PR 合并时间和精确 patch；只处理实际机制、接口与纠错事件 | 已检查 | 仅静态审阅，不复现、无生产性能保证 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-diffusion-3-research-paper) | 03-05 官方 SD3 技术说明、同题作者研究页及相邻 TripoSR 当日发布；后者与 arXiv #681 同家族归并 | 已检查 | SD3 不把后续论文／权重作为当日事件；TripoSR 测量未复现 |

[入口、查询、停止点、版差及排除依据](../_sources/daily-20240306/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：stochastic speculative sampling、embedding 与后端正确性](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-04&until=2024-03-06) | 2024-03-05 | 将贪心验证改为随机接受／拒绝剩余采样，并将非因果 embedding 执行与序列/逐 token 输出分开。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：随机采样归 `INFER-SPECULATIVE-DECODING` [Ch48 Exact Acceptance](../../../../books/part-05-inference-system/48-speculative-decoding.md#exact-acceptance-机制)；其余为实现合同，仅报告 |
| [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://arxiv.org/html/2403.02310v1) | 2024-03-05 | 从静态混批优化变为在途 Decode 优先的 token-budget 调度和受 TBT 约束的容量比较。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PREFILL` [Ch43 Chunked Prefill](../../../../books/part-05-inference-system/43-prefill.md#chunked-prefill) |
| [DéjàVu: KV-cache Streaming for Fast, Fault-tolerant Generative LLM Serving](https://arxiv.org/html/2403.01876v1) | 2024-03-05 | 把 layer/token KV streaming 同时用于分阶段交接、microbatch 换出和 checkpoint 恢复。2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 Handoff](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机)，`INFER-REQUEST-LIFECYCLE` [Ch42 恢复资格](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#恢复必须覆盖下一步会读取的状态) |
| [CLLMs: Consistency Large Language Models](https://arxiv.org/html/2403.00835v1) | 2024-03-05 | 用 Jacobi 离轨状态到固定点的一致性目标改善并行解码收敛，而不是外挂 draft。2 + 2 + 2 = 6 | 标准完成 | 仅报告：该模型训练机制局部对照，不授原 target 随机等价 |
| [Direct Alignment of Draft Model for Speculative Decoding with Chat-Fine-tuned LLMs](https://arxiv.org/html/2403.00858v1) | 2024-03-05 | drafter 对齐 Chat target 的分布与 proposal overlap，不再仅取同 tokenizer 通用小模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受特定 drafter、目标模型和估算口径限制 |
| [LLM-PQ: Serving LLM on Heterogeneous Clusters with Phase-Aware Partition and Adaptive Quantization](https://arxiv.org/html/2403.01136v1) | 2024-03-05 | 以阶段成本、模型扰动和设备预算联合选择层放置、微批与位宽。2 + 2 + 2 = 6 | 标准完成 | 仅报告：离线规划器有负载/硬件校准前提 |
| [HeteGen: Heterogeneous Parallel Inference for Large Language Models on Resource-Constrained Devices](https://arxiv.org/html/2403.01164v1) | 2024-03-05 | 在 batch 1 端侧，CPU 承担部分线性计算而非仅存权重，重叠 GPU 搬运。2 + 2 + 2 = 6 | 标准完成 | 仅报告：单机 OPT/PCIe 小批实验 |
| [NoMAD-Attention: Efficient LLM Inference on CPUs Through Multiply-add-free Attention](https://arxiv.org/html/2403.01273v1) | 2024-03-05 | 量化 key 为编码，用寄存器内 LUT 算 attention logits，改变 CPU 执行瓶颈。2 + 2 + 2 = 6 | 标准完成 | 仅报告：带近似的 AVX2 CPU 实例 |
| [IntactKV: Improving Large Language Model Quantization by Keeping Pivot Tokens Intact](https://arxiv.org/html/2403.01241v1) | 2024-03-05 | 量化权重之上保留由全精度模型生成的固定 prefix KV，或校准该独立 artifact。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定前缀和特定量化路径局部证据 |
| [On the Compressibility of Quantized Large Language Models](https://arxiv.org/pdf/2403.01384v1) | 2024-03-05 | 量化码流仍可无损再压缩，且量化方式改变权重压缩与加载收益。2 + 2 + 2 = 6 | 标准完成 | 仅报告：分离参数加载与真实推理效果 |
| [DenseMamba: State Space Models with Dense Hidden Connection for Efficient Large Language Models](https://arxiv.org/html/2403.00818v1) | 2024-03-05 | 区分跨时间递归状态与跨层 shallow hidden 融合，选择性补回深层表示。2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模比较不改长上下文状态边界 |
| [LAB: Large-Scale Alignment for ChatBots](https://arxiv.org/html/2403.01081v1) | 2024-03-05 | taxonomy 驱动 skill/knowledge data 合成，分阶段对齐与 replay 分别支撑覆盖及保留。2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合证据，不单因归因 |
| [Mitigating Catastrophic Forgetting in Large Language Models with Self-Synthesized Rehearsal](https://arxiv.org/html/2403.01244v1) | 2024-03-05 | 原训练集不可用时，将演练数据的生成、输出改写、样本选择分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有模型与合成任务协议的实证案例 |
| [Predictions from language models for multiple-choice tasks are not robust under variation of scoring methods](https://arxiv.org/html/2403.00998v1) | 2024-03-05 | 固定题目改变选项映射及打分方式即可改变逐题预测，不把评分口径视为无关。2 + 2 + 2 = 6 | 标准完成 | 仅报告：语用案例，不给生产评分统一规则 |
| [API Is Enough: Conformal Prediction for Large Language Models Without Logit-Access](https://arxiv.org/html/2403.01216v1) | 2024-03-05 | 不开放 logits 的模型仍可通过多次采样、输出相似性和校准构造候选预测集。2 + 2 + 2 = 6 | 标准完成 | 仅报告：边际覆盖与调用预算绑定 |
| [Reward Model Learning vs. Direct Policy Optimization: A Comparative Analysis of Learning from Human Preferences](https://arxiv.org/html/2403.01857v1) | 2024-03-05 | 用函数类、正则温度和错设条件比较两类优化，挑战统一排名。2 + 2 + 2 = 6 | 标准完成 | 仅报告：定理设定不覆盖真实大模型训练 |
| [Critical windows: non-asymptotic theory for feature emergence in diffusion models](https://arxiv.org/html/2403.01633v1) | 2024-03-05 | 用组间分离与组内变异限定扩散轨迹何时锁定特征，而不是把步数当均匀贡献。2 + 1 + 2 = 5 | 标准完成 | 仅报告：分布假设与 SD2.1 观测不可合并 |
| [Transformers Provably Learn Feature-Position Correlations in Masked Image Modeling](https://arxiv.org/html/2403.02233v1) | 2024-03-05 | 在受限输入模型中分开局部 feature-position 与位置相关路径，给出 mask 训练产生位置分工的条件。2 + 1 + 2 = 5 | 标准完成 | 仅报告：单层理想化学习解释 |
| [Non-autoregressive Sequence-to-Sequence Vision-Language Models](https://arxiv.org/html/2403.02249v1) | 2024-03-05 | 固定 query 并行解码、CTC 边缘化多重对齐，替代逐输出 token 的生成路径。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限查询长度和任务的架构案例 |
| [Self-Retrieval: Building an Information Retrieval System with One Large Language Model](https://arxiv.org/html/2403.00801v1) | 2024-03-05 | 将文档和定位内化为自然语言索引，改为候选生成与自评，不只更换 embedding。2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索语料随参数而非外部索引更新 |
| [ToolNet: Connecting Large Language Models with Massive Tools via Tool Graph](https://arxiv.org/html/2403.00839v1) | 2024-03-05 | 从全量工具描述改为按历史转移图只暴露局部候选，改变提示成本和召回约束。2 + 2 + 2 = 6 | 标准完成 | 仅报告：展示候选生成，不是授权与可执行性保证 |
| [Greed is All You Need: An Evaluation of Tokenizer Inference Methods](https://arxiv.org/html/2403.01289v1) | 2024-03-05 | 固定词表比较不同分词路径，分离词表算法与运行时切分策略的效果。2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语内在指标，不证明更换已训练 tokenizer 可行 |
| [LoRA Meets Dropout under a Unified Framework](https://arxiv.org/html/2403.00812v1) | 2024-03-05 | 少量可训练参数不免除过拟合；比较位置、结构与 train–inference 正则化。2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型与任务局部对照 |
| [STAR: Constraint LoRA with Dynamic Active Learning for Data-Efficient Fine-Tuning of Large Language Models](https://arxiv.org/html/2403.01165v1) | 2024-03-05 | 直接把 entropy sampling 配给 LoRA 可能不如随机，需要校准和动态不确定性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定本实验的数据选择与实现 |
| [SCott: Accelerating Diffusion Models with Stochastic Consistency Distillation](https://arxiv.org/html/2403.01505v1) | 2024-03-05 | consistency distillation 的相邻状态由随机 SDE 路径而非固定 ODE 求解器产生，改变少步效果。2 + 1 + 2 = 5 | 标准完成 | 仅报告：少步质量对照，不把求解器推广为通用加速保证 |
| [ViewDiff: 3D-Consistent Image Generation with Text-to-Image Models](https://arxiv.org/html/2403.01807v1) | 2024-03-05 | 在 denoiser 中加 3D volume rendering 与跨图注意力，共同生成多视角而非独立图像。2 + 2 + 2 = 6 | 标准完成 | 仅报告：实例多视角一致性不等于可执行的世界状态 |
| [Revisiting Dynamic Evaluation: Online Adaptation for Large Language Models](https://arxiv.org/html/2403.01518v1) | 2024-03-05 | 把 test-time update 的累计损失与额外 FLOPs 一起比较，并测试 reset 边界。2 + 2 + 2 = 6 | 标准完成 | 仅报告：PG-19 自回归评价不等于在线服务合同 |
| [Masked Thought: Simply Masking Partial Reasoning Steps Can Improve Mathematical Reasoning Learning of Language Models](https://arxiv.org/html/2403.02178v1) | 2024-03-05 | 在原监督轨迹内扰动可见 reasoning token，不增加外部标注，改变过度依赖近期 token 的训练设计。2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部数学题训练介入，不授真实理由 |
| [InfiMM-HD: A Leap Forward in High-Resolution Multimodal Understanding](https://arxiv.org/html/2403.01487v1) | 2024-03-05 | 用分辨率适配与视觉特征压缩避免高分辨率图片线性挤满语言侧序列。2 + 2 + 2 = 6 | 标准完成 | 仅报告：输入细节和模型数据同时变化 |
| [xT: Nested Tokenization for Larger Context in Large Images](https://arxiv.org/html/2403.01915v1) | 2024-03-05 | 局部切块编码与全局 context encoder 分责，保细节又回收全局视野。2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类/分割证据不是通用视觉 token 压缩定律 |
| [Information Flow Routes: Automatically Interpreting Language Models at Scale](https://arxiv.org/html/2403.00824v1) | 2024-03-05 | 一次前向的归因生成候选子图，减少对手写替换模板的依赖，但与因果干预回答不同。2 + 1 + 2 = 5 | 标准完成 | 仅报告：归因子图不是已识别的完整因果回路 |
| [Merging Text Transformer Models from Different Initializations](https://arxiv.org/html/2403.00986v1) | 2024-03-05 | 先用保持函数的 head/残差坐标置换，再评估独立训练模型的插值障碍。2 + 1 + 2 = 5 | 标准完成 | 仅报告：MultiBERT 与 GLUE 证据未解决通用合并 |
| [DMoERM: Recipes of Mixture-of-Experts for Effective Reward Modeling](https://arxiv.org/html/2403.01197v1) | 2024-03-05 | 奖励模型把任务间稀疏选择和任务内多评分组合分层，避免将不同偏好人口丢进同一打分器。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受 task 标签和单任务优化评价限制 |
| [Training Unbiased Diffusion Models From Biased Dataset](https://arxiv.org/html/2403.01189v1) | 2024-03-05 | 用扩散时刻的 density ratio 同时重加权并校正 score，不把干净分布比率沿用整条加噪轨迹。2 + 1 + 2 = 5 | 标准完成 | 仅报告：参考分布和有限样本决定纠偏证据 |
| [Answerability in Retrieval-Augmented Open-Domain Question Answering](https://arxiv.org/html/2403.01461v1) | 2024-03-05 | 随机负样本训练得到的拒答率在语义相关负例处失效，需更换训练和验收的负例人口。2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成反事实诊断不等于现场误答率 |
| [Not all Layers of LLMs are Necessary during Inference](https://arxiv.org/html/2403.02181v1) | 2024-03-05 | 固定权重，用浅层 next-token 概率与 gap 选择输入条件的停止层，不把固定剪层当唯一省算方案。2 + 1 + 2 = 5 | 标准完成 | 仅报告：没有长生成中缺层 KV 及服务 SLO 证据 |
| [Contrastive Region Guidance: Improving Grounding in Vision-Language Models without Training](https://arxiv.org/html/2403.02325v1) | 2024-03-05 | 在同一模型显式对比有无 ROI 提示的 logits，有框生成与无框重排改变不同运行控制点。2 + 2 + 2 = 6 | 标准完成 | 仅报告：两路计算和候选框质量不等于识别因果来源 |
| [Stable Diffusion 3: Research Paper](https://stability.ai/news-updates/stable-diffusion-3-research-paper) | 2024-03-05 | MMDiT 把模态参数分开、注意力互通；官方披露同时给出 Rectified Flow 权重与可移除 T5 的部署取舍。2 + 2 + 2 = 6 | 标准完成 | 仅报告：技术披露不是当日权重发布或论文完整实验 |
| [TripoSR: Fast 3D Object Reconstruction from a Single Image](https://arxiv.org/html/2403.02151v1) | 2024-03-05 | 在继承 LRM 的 triplane 上取消显式相机参数条件，变更单图重建的部署输入合同。2 + 1 + 2 = 5 | 标准完成 | 仅报告：单图物体重建不是经校准的世界状态 |
| [Why are Sensitive Functions Hard for Transformers? v3](https://arxiv.org/html/2402.09963v3) | 2024-03-05 | 重要修订，收窄有限代数对象上的敏感度推论；不重复评分。 | 深入完成 | 仅报告：纠正本论文中的具体推论，不推广到一般正则语言 |
| [Transformer-based Causal Language Models Perform Clustering v2](https://arxiv.org/html/2402.12151v2) | 2024-03-05 | 重要修订，在合成设定新增用 task identity 预训练及限定更新范围的干预；不重复评分。 | 深入完成 | 仅报告：合成任务中的表示和可编辑性证据 |

## 4. 证据与知识整合

### [llama.cpp：stochastic speculative sampling、embedding 与后端正确性](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-04&until=2024-03-06)

[#5625 合并版](https://github.com/ggml-org/llama.cpp/commit/6d341ab6c53cd51f2921d986d0090cc8b049b39a.patch)在 speculative 示例增加随机分支：以实际采得的 draft token 比较 target/draft 概率；拒绝后按 token ID 对齐分布，再截断负差并归一化。固定 prefix、同一候选域、正确归一化时，经典单次接受路径交付的质量为 `min(p,q)`，剩余路径补 `max(p-q,0)`，二者之和是 `p`。但 patch 还包含多分支、grammar、有限精度和历史同步；只确认校正操作存在，不从单草稿数学证明签发整个示例的任意配置等价性。Ch48 的「接受规则」「Exact Acceptance」已明确区分逐 token 一致与分布保持，并点出浮点、零概率、回滚；无需改书。

[#5796 合并版](https://github.com/ggml-org/llama.cpp/commit/29ae62d2ae163e2b68aa0ad3bf2ab4636de0c957.patch)把 Causal cache slot 和 non-causal 当前 batch 输入分开：后者不读取持久 causal KV，以 batch 中的 sequence ID 隔离可见 token；`NONE` 输出 token rows，`MEAN/CLS` 输出按序列索引的向量，server 先取 seq、再按条件回退 token。不能把可 pooling 当成可随意跨 batch 拼接双向上下文，也不比较 embedding 质量。ggml 状态枚举与返回传播是接口增量，不是回滚承诺；SYCL `#5862` patch 的 copy 等待与矩乘 fault、Vulkan `#5835` 的 Q4_0 shader/dispatch 和释放修正分别核对，不把另一后端或混入的历史提交算作统一修复。[JSON grammar 双提交](../_sources/daily-20240306/DISCOVERY.md#按需来源llamacpp)同窗互逆，不算窗末新增保证。上述均为精确代码与作者说明；未跑 build/CI，模型、负载／精度与性能配置没有可归因的本次对照。

### [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://arxiv.org/html/2403.02310v1)

v1 §4 的新增点不在首创 chunked-prefill（[旧 Sarathi](https://arxiv.org/abs/2308.16369)已做），而在每轮优先放在途 Decode，再以预算放正在做及新入队的 Prefill chunks；限制堆进一轮的工作，同时按均匀化减少流水线 bubble。§5.1/图 9–10 使用 openchat_sharegpt4、arxiv_summarization 的请求长度与作者 P99 TBT SLO，对照 Orca/vLLM；Mistral-7B/Yi-34B 与启用 PP 的 LLaMA2-70B/Falcon-180B 是不同配置，不能互换倍率。§5.2 图 11 检查重复回读已形成 KV、小 GEMM 的开销；更小预算不是免费，也不能把作者所谓 stall-free 扩成任何长序列、排队或取消情形的无停顿保证。Ch43「Chunked Prefill」已给出 chunk→重新获得调度权→TTFT/TPOT 取舍，并直接引用同论文；Ch56「Prefill 的抢占边界不应等于执行 Chunk 边界」进一步分开执行块与抢占。未复现实验，不以旧版本产品基线预测今版吞吐。

### [DéjàVu: KV-cache Streaming for Fast, Fault-tolerant Generative LLM Serving](https://arxiv.org/html/2403.01876v1)

v1 §3–4/图 7：把 KV 写出重叠到 layer 计算或其它 pipeline microbatch 的 token 计算；三种消费方不同。Prefill→Decode 是交接，CPU swap 是暂放并返回原计算轨，replica 是候选恢复点；不能由一个已发出的 byte copy 推断三个都提交。§5 的 A100/V100、半精度 GPT2/OPT/BLOOM 服务对照分别度量 streaming 微基准、OPT-66B/BLOOM-176B 的 E2E、通过 swap 扩 batch 和注入故障（OPT-66B 四阶段）。微基准 500 输入/500 输出且只用 TP；故障段 500 输入/1000 输出并恢复到最近复制步骤，不是同一个 workload，允许重做未复制部分。没有证实在途取消、并发故障、任意随机状态或 exactly-once。Ch55 已要求目标 cache 就绪、身份与生命周期确认方可 handoff；Ch42 分清写出、提交、设备可消费与真正恢复，覆盖该机制长期不变量。保留历史实现组合，不另写章节。

### [CLLMs: Consistency Large Language Models](https://arxiv.org/html/2403.00835v1)

v1 §3 从基础 AR 生成可收敛的 Jacobi trajectory，把其中离轨序列与固定点作为一致性学习对象，并保留 AR 损失；运行时仍从已定 prefix 计算，迭代预测整个候选窗口。§4 表 1–3 用 LLaMA2-7B/DeepSeek-Coder-7B、A100 40GB 环境比较原先微调、Jacobi/lookahead、Medusa/独立 draft，按领域任务和 MT-Bench 分开看；后者的 stationary/fast-forwarding 增幅较小。报告的墙钟比是这些训练与解码配对，不是任意目标分布的无损加速。Ch48 已在 Jacobi 分支分清轨迹训练、训练后 target 与旧 checkpoint；这里留具名历史实验。

### [Direct Alignment of Draft Model for Speculative Decoding with Chat-Fine-tuned LLMs](https://arxiv.org/html/2403.00858v1)

v1 §2–3/图 1–2：先制备 115M 小模型，再用 Llama 2 Chat 7B 产生对齐数据，比较 KL、TV 和兼顾训练稳定的 TVD++。Dolly、CNN-DM、XSum 下考查 draft 3/5 的 memory-bound speed-up 代理和 block efficiency；预训练约 600B token 不能从“drafter 小”省略。这里的收益是提高 proposal overlap，target 仍拥有验证和提交；MBSU 是该模型与算法估算，不是 A/B 服务尾延迟或所有 target 无需重训。Ch48 已有 TV 与接受率目标边界，本实现不改普遍判断。

### [LLM-PQ: Serving LLM on Heterogeneous Clusters with Phase-Aware Partition and Adaptive Quantization](https://arxiv.org/html/2403.01136v1)

v1 §3–4 以手头 GPU、网络、长度、可用位宽和层扰动 proxy 为输入，离线联合选层划分、微批规模及位宽；prefill 与 decode latency 分开建模，但不自动等于在线 P/D 拆池。§6 与 PipeEdge+均匀量化、均匀规划的对照用相应 OPT/BLOOM 和不同 GPU 组合，质量用 C4、WikiText2、PTB 困惑度；阈值需手调，而且单 batch E2E 不证明生产排队 SLO 或代价最优。没有采用新的部署通则。

### [HeteGen: Heterogeneous Parallel Inference for Large Language Models on Resource-Constrained Devices](https://arxiv.org/html/2403.01164v1)

v1 §3–4 对线性层以横向计算分配和异步协调避免「CPU 只保存权重，GPU 等搬运」；offset 选择有 CPU kernel、GPU kernel、PCIe 路径的 profiling 前提。§5/图 8 的 OPT 6.7B–30B、24GB A10/PCIe、batch 1、512 输入/64 输出，与 Accelerate/DeepSpeed/FlexGen 比较，以近似显存占用为参照，部分 baseline OOM。大 batch、不同互联、GPU 全驻留可能改变交叉点；不把能装下等同更快，或把批量推理宣称为实时服务。保留单机实例。

### [NoMAD-Attention: Efficient LLM Inference on CPUs Through Multiply-add-free Attention](https://arxiv.org/html/2403.01273v1)

v1 §3/图 1 给出 key-only product quantization、按 query 算 codebook 点积、8-bit LUT 放入 SIMD 寄存器并查表聚合的路径；不是所有 Attention 算术都消失，也不是无损。§4/图 4 用双 Xeon E5-2695 v3 AVX2 的 16-/4-bit 权重 CodeLLaMA-7B，最长约 16K prompt、生成 4096 token，分开 prefill 和 decoding；WikiText-2/PTB PPL 是另一质量检查，不能据此证明任意长文本任务无退化。lookup 布局/ISA、建表和相对误差是采用条件；不迁移到 GPU。

### [IntactKV: Improving Large Language Model Quantization by Keeping Pivot Tokens Intact](https://arxiv.org/html/2403.01241v1)

v1 §2–3 先观察初始 token 的 attention pivot，再从全精度模型离线构造一个从 BOS 开始的连续 prefix cache；固定系统 prompt 可扩展该范围，另外可把已保存 KV 视为可校准参数。校准后的数值不再是全精度模型原样 KV。§4 表 1–3 主要在 LLaMA/LLaMA2/Vicuna、INT3-group128 的 weight-only 设置与 AWQ、GPTQ 等核对 PPL、MMLU/QA；§6 明记激活/KV 整体低位直接乘法不易兼容。固定 prefix 身份、位置及模型变体必须相符，不将结果扩大到每 token 任意保留或整体无损。

### [On the Compressibility of Quantized Large Language Models](https://arxiv.org/pdf/2403.01384v1)

v1 PDF §3–5/Tables 2–6 区分有损量化与对量化码流的无损压缩。Zstd/FSE/Huffman 在 OPT 的 SmoothQuant 权重比部分 LLM.int8 路径更可压缩，且压缩率随层与量化方式变；权重压缩收益不意味着 activation 同向。§5.2 不是只有文件字节：i7-9700/64GB DDR4/KIOXIA XG6 的 SSD→主存测试，比较单线程 mmap/read 读原数据与先读后解压，确见部分加载缩短；未把 PCIe/HBM、完整模型计算、输出 token 延迟或 SLO 纳入。若带宽不再主导，解压与设备 staging 有可能吃掉收益。文章的熵/准确率关系是局部推断，不当成定律。

### [DenseMamba: State Space Models with Dense Hidden Connection for Efficient Large Language Models](https://arxiv.org/html/2403.00818v1)

v1 §3 图 1 的 selective hidden fusion 访问同 token 的早层表示，与增加可随机寻址 token history 不同。§4 在共享样本库设置下用小型 RetNet、Mamba 对应基线，并查看 350M/1.3B 等对照；代表性 commonsense few-shot 或 zero-shot 提升没有测出无限距离保持，也不无条件保持推理成本。Ch22 的固定历史状态约束仍成立；保留局部架构证据。

### [LAB: Large-Scale Alignment for ChatBots](https://arxiv.org/html/2403.01081v1)

v1 §3–4 的 taxonomy leaves 有初始人工例、来源和能力结构，以条件生成与筛查扩大知识／技能训练样本；分阶段训练配 replay，不把它们混为一种方法。Llama-2-13B、Mistral-7B 由 Mixtral-8x7B-Instruct 作老师，表 2 及 MT-Bench、MMLU 等对比提供整套 recipe 的观察，同行 baseline 部分改变教师、数据或训练方法；不能单独归因 taxonomy 或宣称所有任务防遗忘。数据覆盖与顺序仍需按当前 Ch27/29 的任务分布和旧新 holdout 验收，未获得值得改写的普遍结果。

### [Mitigating Catastrophic Forgetting in Large Language Models with Self-Synthesized Rehearsal](https://arxiv.org/html/2403.01244v1)

v1 §4 图 2：base 通过少量示例合成，最新阶段的 checkpoint 改写目标，最后选高质量和多样样本作回放。§5/附录以 SuperNI 的 10 个顺序任务、每任务 2,000/500 样本以及 Llama-2-7B/Chat、Alpaca-7B 比较传统 rehearsal、subset 和合成分支；模块对照支持作者的有限归因，但不能精确分离整个训练方案的产生成本、selector 或不存在的原预训练数据。合成 rehearsal 是替代来源而非旧任务真值；Ch29 保留可信旧数据、附验证与保守退路的选择仍有效。

### [Predictions from language models for multiple-choice tasks are not robust under variation of scoring methods](https://arxiv.org/html/2403.00998v1)

v1 §3–4/图 2–3 在相同语用案例对比自由生成、选项字符串、标签和评分量表，再比较逐题选择及对人类答案的拟合。多数情况下标签打分表现靠前，GPT-instruct 与自由生成是反侧，不能指定统一最佳口径。项目只采用「评估输出映射是 evaluator 的一部分」的例证；不把一个语用实验外推全部多选测评。

### [API Is Enough: Conformal Prediction for Large Language Models Without Logit-Access](https://arxiv.org/html/2403.01216v1)

v1 §3–4、附录 A：同一问题重复取样，频次给粗次序，用非重复答案数反映 prompt 级多样性，再以候选和最高频答案的语义相似度细分同频候选；校准集设非一致性门槛，显式比较 prediction-set 容量。TriviaQA 等协议中的黑盒 top-k 及可见 logit CP 不是同一种访问成本。原命题用 i.i.d. 校准/测试给边际覆盖，不是每问题置信、事实保证或固定次数服务成本，与当前通用验收原则不冲突。

### [Reward Model Learning vs. Direct Policy Optimization: A Comparative Analysis of Learning from Human Preferences](https://arxiv.org/html/2403.01857v1)

v1 §4–6 比较的是 log-linear policy、线性奖励类及相应数据覆盖下的 gap，区分 exact oracle、近似优化以及 reward 不可实现。错设 Theorems 6.1/6.2 的上界里，RLHF 有不能仅靠增加样本消去的拟合误差项；DPO 温度相关项也与策略近似有关，不能略掉。§5 的 projected gradient/natural gradient 收敛假设不等于真实 PPO/DPO 的训练保证。只采用「偏好数据规模不是唯一分界，错设和温度会改变比较」的理论实例，不排综合系统的优劣。

### [Critical windows: non-asymptotic theory for feature emergence in diffusion models](https://arxiv.org/html/2403.01633v1)

v1 §4–6 的 master bound 用候选类之间及类内的分离限制何时能区别某属性，对强 log-concave 的混合成分可实例化到高斯，允许多个特征在不同时间固定。§7 图 3–4 是 SD2.1 生成样本上再加噪/去噪的协议，不是把定理直接证明到真实模型，也不是任意 sampler 的时间表。等长时间步不等于均匀语义贡献可以作为局部案例，未改 Flow 章节路径。

### [Transformers Provably Learn Feature-Position Correlations in Masked Image Modeling](https://arxiv.org/html/2403.02233v1)

v1 §2、4，Theorem 4.1：给一层 softmax attention、人为分区域/正交 feature 的数据、分离度与指定学习率，重建 loss 下降时 masked query 主要访问同区的可见 patch。正负信息差的推导路径不同；§6 图 3 的 MAE、MoCo v3、DINO、DeiT 注意力多样性是不同训练法的观察，不把图当机制识别或普通视觉模型定理。

### [Non-autoregressive Sequence-to-Sequence Vision-Language Models](https://arxiv.org/html/2403.02249v1)

v1 §3 的 learned query slots 同时输出，在可折叠为同一文本的 blank/重复路径上求和，避免按 token 发起多个 forward；这不是能任意建模输出的所有因果依赖。§4–5 表 1/6–10 以 OFA 贴近的训练配置对比，另外看 CE/Q-CTC、蒸馏和 query 数。grounding、caption 和不同长度的表现不能合并，固定 query 还带来输出长度预算与并行计算量；常数轮不等每个模型的常数总成本。

### [Self-Retrieval: Building an Information Retrieval System with One Large Language Model](https://arxiv.org/html/2403.00801v1)

v1 §3–4 用文本形式索引内化明确语料，以自回归候选生成及自评重排；不是无索引地检索模型任意记忆。§5 表 2–3 在既定语料看 passage/document 召回和下游 EM，与产自外部 BGE 的检索、StableLM-3B reader 的对照使用不同索引构建途径。系统设计差额在更新、可追溯性与制备成本，不宣称参数索引可替代随时变化的权威资料、访问控制或 freshness 合同。

### [ToolNet: Connecting Large Language Models with Massive Tools via Tool Graph](https://arxiv.org/html/2403.00839v1)

v1 §3 静态图用成功轨迹中工具切换估边，动态图用有回报的调用序列更新候选。§4–7 对比把全描述、检索和图邻域交给模型的任务条件，工具清单规模增大时，邻域选择节约上下文，但未见过的工具路径可能被裁掉。图产生候选，不拥有工具权限、参数校验和动作提交权；依据不够让生产图在未知权限下自动更新。

### [Greed is All You Need: An Evaluation of Tokenizer Inference Methods](https://arxiv.org/html/2403.01289v1)

v1 §2–4 交叉比较四套 vocab 方法、三种词表大小、七种切分方法。单词形态和信息指标上，官方对应的 merge 决策不总优于 greedy，有些差异来自 inference 而非 vocab 的形成。英语内在指标和 SaGe 的形态优势不保证下游训练收益；已训练 checkpoint 仍绑定原词表、切分及特殊 token 规则。

### [LoRA Meets Dropout under a Unified Framework](https://arxiv.org/html/2403.00812v1)

v1 §3–4 把隐藏层 dropout 分解为位置、屏蔽结构和训练/推理补偿，表 1–2 用 RoBERTa-large NLU、GPT2-Medium/Llama2-7B NLG 与不做 dropout 对照，在其小数据中发现低秩更新仍可能过拟合。HiddenKey 的双向 KL 补偿需要两次 forward，§6 明示训练成本；不从这些任务推导所有秩、模型或 data regime 的统一设置。

### [STAR: Constraint LoRA with Dynamic Active Learning for Data-Efficient Fine-Tuning of Large Language Models](https://arxiv.org/html/2403.01165v1)

v1 §4–7 的 probe 将 LoRA 的 uncertainty gap 与分类 calibration 分开，直接用 PE/ME 的试验可落后随机；加入动态度量和 dropout/weight-decay 后在受测数据上恢复，§7.2 拆开若干组件。结果不证明 entropy 在所有任务不适用，也不省掉获取未标注池、打分与迭代训练的成本。仅留「先用随机对照验证选择器」的本地案例。

### [SCott: Accelerating Diffusion Models with Stochastic Consistency Distillation](https://arxiv.org/html/2403.01505v1)

v1 §4/图 3 在相邻 consistency targets 中改用带噪的 solver；合成任务用于较受控地比较 ODE/SDE。§5 表 2–4 在 SD1.5/RV5.1、MSCOCO-2017/MJHQ-5K 的有限步数比较 FID 和图文分数，含等步数 solver 对照。这里证据支持受测低步数质量，不保证 GPU 绝对速度、随机 solver 总更好或任何蒸馏泛化。

### [ViewDiff: 3D-Consistent Image Generation with Text-to-Image Models](https://arxiv.org/html/2403.01807v1)

v1 §3–4 在同一去噪过程引入 3D 体渲染约束与跨帧交互，另有自回归扩视角；不是「生成多张后挑几张」。CO3D 真实图像集合上的按类 FID/KID 和示例支持特定实例多视角保存，不等真三维可泛化或动作转移正确。作为生成表观一致性的局部案例保留，不交给 World Model 当环境状态。

### [Revisiting Dynamic Evaluation: Online Adaptation for Large Language Models](https://arxiv.org/html/2403.01518v1)

v1 §2–3/图 1–4：模型只用已见 token 做在线 SGD，比较重叠窗口、Transformer-XL-style update 和书本边界 reset，画 PG-19 增量 log-loss/计算 Pareto。在线更新省不掉反传与 optimizer 内存，cross-book 变化也会改变 reset 价值；没有同时给出多租户隔离、per-request 运行量或质量协议。论文的 offline evaluation 不当生产动态训练建议。

### [Masked Thought: Simply Masking Partial Reasoning Steps Can Improve Mathematical Reasoning Learning of Language Models](https://arxiv.org/html/2403.02178v1)

v1 §2–3 在训练输入的已有思路 token 上作掩码，不拿线上生成思路做真实证明。表 1–3 测 Llama2/Mistral、GSM8K/MATH 的不同 SFT 和外部数据增强，另对比比例/warm-up。结果支持任务设置下的局部正则化，解释用 attention/案例不是对正确因果过程的识别；仅报告少量改动的训练分支。

### [InfiMM-HD: A Leap Forward in High-Resolution Multimodal Understanding](https://arxiv.org/html/2403.01487v1)

v1 §3/图 4–5 将高分辨率局部视觉信息压缩再供语言侧消费，并让训练/推理分辨率与真实图大小相配。§4 表 2–3/消融区分 general VQA 和强 OCR/文字需要的数据；有处理细字带来的质量收益，但不同模型的数据混合、encoder、视觉 token 预算无一律等配。结论不扩大为对任何密集图像的无损压缩。

### [xT: Nested Tokenization for Larger Context in Large Images](https://arxiv.org/html/2403.01915v1)

v1 §4 先对各局部区域编码，然后在聚合表征里构造跨区语境，再将 context 回供定位/任务头。§5–6 将仅 crop/downsample 与大图分类、分割对照，并看 context encoder 深度/分辨率的边际作用。这些是保全局与局部视觉信息的实例；不是文字视觉 LLM 语义保持证明，也不意味着扩大分辨率没有计算代价。

### [Information Flow Routes: Automatically Interpreting Language Models at Scale](https://arxiv.org/html/2403.00824v1)

v1 §2–4 先一次 forward 记录激活，再计算节点与边的贡献度，从最终预测追子图；模板补丁则直接干预中间状态。§3 的 IOI 和 greater-than 在 GPT2-small/OPT-125M 等模型中，作者报告部分 head 重合，但选用不同对比模板时差异不总一致；计算减少不能换成因果证明，解释需结合反例或受控干预。只留候选抽取与因果验证分责的证据。

### [Merging Text Transformer Models from Different Initializations](https://arxiv.org/html/2403.00986v1)

v1 §3 在 MultiBERT 的 feature matching 中保留 attention head 结构，允许模型间 head 对应不同；Add&Norm 将跨层 residual 协商绑定成共享的置换，不是每层任意重排。§5 表 1–2、GLUE 对照较 naive averaging 有些降低 loss barrier，但 residual 置换的好处与任务目标有关，不能把插值障碍变小当成无损合并或异构解码器通则。

### [DMoERM: Recipes of Mixture-of-Experts for Effective Reward Modeling](https://arxiv.org/html/2403.01197v1)

v1 §3–4 的五类任务外层 top-1 选评估人口，内层在固定 task 以多个 LoRA capability experts 及 MLP 聚合。§6 表 3 用 pairwise preference 检验 RM，图 5 的 BoN/PPO 只对 roleplay，且 KL 协议不同；不能把外层稀疏引申为所有内层稀疏、或者多人主观偏好已完全分解。保留任务混用有干扰的局部实例，不写通用配方。

### [Training Unbiased Diffusion Models From Biased Dataset](https://arxiv.org/html/2403.01189v1)

v1 §3 用小参考集训练带噪时刻的 density ratio discriminator，再把估计比率放进 reweight 与 score correction 两处。§4 表 1 固定实验配置比较参考集、偏置集、固定比率与时变比率；CIFAR-10 在 50% 参考集比例下，新法虽优于只用参考集，但与固定比率的差距比低参考比例时小。图 4 的 FID 进展亦不意味着 recall 全改善。结论限指定 reference 的支持与估计，不能宣称任何原始偏差都可消除。

### [Answerability in Retrieval-Augmented Open-Domain Question Answering](https://arxiv.org/html/2403.01461v1)

v1 §3–4、表 2：以 NQ、T5-Large/XL 复验随机配段落的拒答训练，测试换成包含问题相关对象但无答案的合成段落时，拒答率明显跌落；加入 SQuAD 2.0 hard negatives 在此协议恢复。段落由 ChatGPT 生成且比较是特定语料和模型，不能用为生产风险比例。可复用的是为「语义接近但不支持」单列评估人群，不把相关度当 answerability。

### [Not all Layers of LLMs are Necessary during Inference](https://arxiv.org/html/2403.02181v1)

v1 §3 通过浅层的 top 概率和 top-1/2 gap 设早停条件，不改基础权重而改变执行深度。§4 表 1–3 在 OPT/Llama2 的有限 few-shot QA、分类、规则理解协议按平均层量对照；没有把判据计算、batch prompt 工作与长期 autoregressive KV 的完整开销证到生产。只支持输入条件的局部节省，不授跳层状态可跨后续解码复用。

### [Contrastive Region Guidance: Improving Grounding in Vision-Language Models without Training](https://arxiv.org/html/2403.02325v1)

v1 §3–4 有框时对比同一模型的带框与对照输入的输出 score；无框时由 GroundingDINO 等产生框再区分候选，额外执行和 proposals 召回都计费。ViP-Bench 用 GPT-4 评审 LLaVA-1.5/1.6 的若干能力，整体改善并伴 34B 的语言生成子类退化；有框的评测不能替代无框定位。推断的是区域敏感性，不把两路 contrast 当完整的视觉因果鉴别。

### [Stable Diffusion 3: Research Paper](https://stability.ai/news-updates/stable-diffusion-3-research-paper)

03-05 厂商发布页「Architecture Details」「Improving Rectified Flows by Reweighting」「Flexible Text Encoders」：相较只共享同一参数块，MMDiT 让文本和图像各有参数而共享拼接后的注意力访问；Rectified Flow 的采样时间权重偏中段，不把直线路径和少步表现等同为任何 solver 的理论保证。官方去掉 T5 的人评切片，文字渲染退化比美学更显著，因此可拆的文本条件不是可无条件裁掉的冗余。文中 4090/8B/排定步数的单图测试是早期结果，仍在 preview，未披露支持可比 SLA 的完整软件、数值精度、样本与硬件对照，未宣称权重可取得。03-06 的 arXiv v1 不作为本窗已读正文；已向相邻日报交接去重，Books 不重复写。

### [TripoSR: Fast 3D Object Reconstruction from a Single Image](https://arxiv.org/html/2403.02151v1)

[当日官方发布](https://stability.ai/news-updates/triposr-3d-generation)与榜 #681 v1 是同一族。v1 §2 在 LRM 的图像 latent→triplane→NeRF 链路不再传相机内/外参，改让模型从单张图隐式适应；并改 triplane 通道、对象 mask 和前景倾斜 crop 监督。§3 的 GSO/OmniObject3D 子集用姿态对齐后的 Chamfer/F-score 对比 OpenLRM 等，不能验原相机坐标还原或将收益单归给删除相机条件。A100 作者运行是单图一次重建，不给生产采样、精度、并发或未知相机可靠性保证；不把静态物体表示当 world dynamics。

### [Why are Sensitive Functions Hard for Transformers? v3](https://arxiv.org/html/2402.09963v3)

原稿 02-15 UTC 提交，公告榜本窗 replacement #1246，精确 [v3 版本记录](https://arxiv.org/abs/2402.09963v3)标 03-03 08:42:07 UTC 提交（不是公告）。对读 [v2](https://arxiv.org/html/2402.09963v2) 和 v3 §5–6：Theorem 6 的宽度严格不等式与敏感性下界框架保留；v3 将此前宽写成「正则语言成员关系」的敏感度分界换成有限幺半群多次乘积的条件，论证对象不同，也对相关附录式号纠错。只保修正后的受限解释，不以旧版本结论推断所有正则语言/模型训练失败。与书稿模型学习/归纳偏置宏观论断不冲突，不修改。

### [Transformer-based Causal Language Models Perform Clustering v2](https://arxiv.org/html/2402.12151v2)

原页 [v2 提交史](https://arxiv.org/abs/2402.12151v2)记录 03-03 20:06:24 UTC；作为 03-05 replacement #1257。对读 [v1](https://arxiv.org/html/2402.12151v1) §3 与 v2 新 §4：合成任务内用已知 task ID 辅助预训练，图 5 对照无预训和只做 instruction CLM；表 2 又比较全量、只改输出 head 和 classifier/switch 对其它合成任务保持的影响。不会把完美验证准确率当真实价值对齐、安全机制或普遍的语义 cluster。贡献是为原本相关地观察到的 hidden-state 聚类增加可干预例子，仍局限作者的合成分布和小模型，没有采用为长期工程结论。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- **本窗隔离：** `SRC-TENCENT-HUNYUAN` 按用户范围未开，不提供该源覆盖、正面证据或 Books 依据。仅在用户明确恢复后重开目标自然日。
- **本窗隔离：** `SRC-BYTEDANCE-SEED` 年筛官方 [论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)/[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)元数据和可见条数不一致，缺论文 5、博客 29 条；已按实际 token 至停止位置并通过具名作者项目和限域查询补线索。未返回的内容不提供候选、Books 或全覆盖保证。取得含缺失条目 ID、目录日期和原文回链的官方 2024 年切片、可信当期官方存档或可回指本窗的明确原始正文，从本日来源记录恢复，不重跑其它来源。

## 6. 复核

复核者：`root`（未撰写本报告的独立复核角色）
结论：通过

核对 14 个每日来源及实际触发，复查全部 41 项材料家族的日期、准入、精确版本证据与 Books 判断；arXiv 新稿与两项修订在公告原榜分别核对，TripoSR 的官方发布与稿件只计一次。随机采样的合并证据不替代多分支等价复现；SD3 官方技术披露与后续精确论文内容分别按窗，不重复采用书稿。抽检范围外领域、工具应用、普通修订、FedRDMA 的通用传输及有名的实现纠错／撤回信号；不逐项重读无关稿。核对 Ch43、Ch48、Ch55 现有机制与报告处置，无需重复写书。外部缺口和暂停来源保留明确重开条件。V3 结构校验通过，未复现论文或代码。
