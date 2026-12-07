# Daily Research — 2025-01-18

**规范：** V3
**窗口：** 2025-01-17 ～ 2025-01-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T11:43:07+08:00

## 1. 结论

44 个家族通过分批准入校准：43 项标准审阅和 1 项同家族重要修订的深入审阅。值得保留的判断：混合分辨率扩散服务可改变调度粒度，但收益取决于同负载图质和 SLO；RAG 调用减少或 listwise 重排调用数相同，都不能单独证明总费用下降；评估 VLM 否定和视觉 codec 时，应分别验否定条件与真实下游生成，常规检索和重建分数都不能替代。Books 有 1 项已有覆盖，其余仅报告，未写书；历史目录、日期和授权保留项不计为零命中或全覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 及 `openai.com/index` 01-14～01-19 的模型、训练、技术报告定点检索；[01-23 Operator 系统卡](https://openai.com/index/operator-system-card/) 窗外。 | 受阻 | 当天完整历史目录未恢复；未获当窗可采用原件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Alignment 目录](https://alignment.anthropic.com/) 的 2025-01 卡片及 01-14～01-19 对齐、Agent、安全评测定点补检；可定位的 [Rare Behaviors 正文](https://www.anthropic.com/research/forecasting-rare-behaviors) 页为 02-25。 | 受阻 | 月度标签及站内结果不构成完整日清单。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/) 与 [Google Research 2025-01](https://research.google/blog/2025/01/)；ZeroBAS 不满足范围，Physics-IQ 的 v1 日期跨日；[Mind Evolution](https://deepmind.google/research/publications/122391/) 的 01-17 是馆藏条目日期，全文链接均去 arXiv，不能替代该版本的公告日。 | 受阻 | 不能用出版目录日期代替相应正文首次公开；指定 Google/OpenReview 家族另隔离。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与 01-14～01-19 基础模型、训练与表示检索；ViTok 按已核 arXiv DOI 合为同一家族。 | 受阻 | 当前目录和有界检索不能证明 01-17 所有发布事件。 |
| SRC-QWEN | [Qwen 博文](https://qwenlm.github.io/blog/) 的 01-14 [Math PRM](https://qwenlm.github.io/blog/qwen2.5-math-prm/) 到 01-27 [Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 边界，并定点检索当窗机制；两发布均窗外。 | 已检查 | 所检查目录切片未见可采用的当窗事件。 |
| SRC-DEEPSEEK | 官网及有日期的 [API 更新记录](https://api-docs.deepseek.com/zh-cn/updates/) 01-17 附近，2024-12-26 V3 与 [01-20 R1](https://deepseek.com/en/news/deepseek-r1/) 边界；没有可采用的当窗模型发布。 | 已检查 | 无。 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)、[研究目录](https://www.kimi.com/en/blog/) 至 01-20 K1.5/上一条 2024 Mooncake；GitHub 官方 org 限 01-16～17 created 查询无新仓。 | 已检查 | K1.5 为窗外；GitHub 创建筛结果仅作补检。 |
| SRC-TENCENT-HUNYUAN | 本次未访问或重试；未使用替代来源补做。 | 受阻 | 不用于覆盖断言，见 §5。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方发布](https://docs.z.ai/release-notes/new-released) 与 `org:zai-org` 限日期结果中的 ComplexFuncBench；GitHub 见一次创建和当日提交，非公开发行。 | 受阻 | 缺 ComplexFuncBench 当窗 artifact 的首次公开凭据，见 §5。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文入口](https://seed.bytedance.com/en/public_papers) 与 01-14～21 对应页面；01-14 DAPT、01-20 X-Dyna 和 01-21 UI-TARS 窗外，VideoWorld 精确日仍未收束。 | 受阻 | 论文目录日期与论文真实公告不同；只重开 VideoWorld，见 §5。 |
| SRC-BAIDU-ERNIE | [官方 ERNIE 博客](https://ernie.baidu.com/blog/zh/) 的架构/训练/推理日期补检与 [官方 repo releases](https://github.com/PaddlePaddle/ERNIE/releases)，所列 `ernie-4.5` 06-30 窗外。 | 受阻 | 未恢复完整当窗历史清单。 |
| SRC-XIAOMI-MIMO | [作者 MiMo 项目](https://github.com/XiaomiMiMo/MiMo) 首发在 2025-04，晚于本窗。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog) 与 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)，定点核到 [MiniMax-01 官方发布 01-15](https://www.minimax.io/news/minimax-01-series-2)，未找到同日重要新发行。 | 受阻 | 近邻发布不是当日完整历史目录。 |
| SRC-ARXIV | 原年月和近五次列表路由、历史回放、Atom 与 12 主题分类的 DataCite `registered`；精确包络和题摘停止点见 [发现记录](../_sources/daily-20250118/DISCOVERY.md)。 | 受阻 | 按日原始正文未完整恢复；已确认事件可审阅，只有当窗候选计数；跨日与先公开分列 §5。 |
| SRC-OPENREVIEW | 指定 `FDruZlKWUb` 家族需原件但本次不可查询、重试或从替代入口恢复；未扩大到平台全站。其余按需源无明确触发。 | 受阻 | 不视为搜索无命中，不采用此家族。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PatchedServe: A Patch Management Framework for SLO-Optimized Hybrid Resolution Diffusion Serving](https://arxiv.org/html/2501.09253v1) | 2025-01-17 | Patch 粒度让异构分辨率请求可合批；需同时核质量与尾部 SLO；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定具体扩散 workload 的系统方案。 |
| [To Retrieve or Not to Retrieve? Uncertainty Detection for Dynamic Retrieval Augmented Generation](https://arxiv.org/html/2501.09292v1) | 2025-01-17 | 对比长答检索触发器，减少外部调用与保住答案质量不是同一目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单模型、小样本和指定检索器的阈值实验。 |
| [Aligning Instruction Tuning with Pre-training](https://arxiv.org/html/2501.09368v1) | 2025-01-17 | 定位预训练语料中原指令覆盖薄弱区域、改写后混入 SFT；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖可访问预训练语料与较强改写模型的局部证据。 |
| [Vision-Language Models Do Not Understand Negation](https://arxiv.org/html/2501.09425v1) | 2025-01-17 | 单独检验否定约束，拆出否定检索和对比选择的失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留 CLIP 家族及指定数据的专门评价结果。 |
| [Authenticated Delegation and Authorized AI Agents](https://arxiv.org/html/2501.09674v1) | 2025-01-17 | 确认用户、代理和受限授权的区别，保留可核验委派与审计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：防御性的兼容框架提议，非标准发布或落地证据。 |
| [Inference-Time Scaling for Diffusion Models beyond Scaling Denoising Steps](https://arxiv.org/html/2501.09732v1) | 2025-01-17 | 同一运行预算可投向初始噪声/路径搜索，不只增加去噪步；2 + 1 + 2 = 5 | 标准完成 | 仅报告：绑定给定扩散模型、验证器和评价。 |
| [Learnings from Scaling Visual Tokenizers for Reconstruction and Generation](https://arxiv.org/html/2501.09755v1) | 2025-01-17 | 瓶颈容量和编码器/解码器扩容对重建与生成效果不同，不能只验重建；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定连续 codec 和固定生成预算的实测边界。 |
| [A Non-autoregressive Model for Joint STT and TTS](https://arxiv.org/html/2501.09104v1) | 2025-01-17 | 联合监督与未配对输入的效果需分开看，另有迭代成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定语音语料与成组任务的局部证据。 |
| [Rethinking Post-Training Quantization: Introducing a Statistical Pre-Calibration Approach](https://arxiv.org/html/2501.09107v1) | 2025-01-17 | 权重约束可作为不读真实标定样本的量化起点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：部分压缩设定的模型分数，不是低比特运行时。 |
| [Gradient Descent Converges Linearly to Flatter Minima than Gradient Flow in Shallow Linear Networks](https://arxiv.org/html/2501.09137v1) | 2025-01-17 | 离散步长在二层线性网络改变收敛速度与终点 sharpness；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定理严格受模型和初始化条件限制。 |
| [Guiding Retrieval using LLM-based Listwise Rankers](https://arxiv.org/html/2501.09186v1) | 2025-01-17 | Listwise 固定调用数下，用重排反馈邻居改善候选集召回；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖构图索引及所测语料与重排预算。 |
| [Split Fine-Tuning for Large Language Models in Wireless Networks](https://arxiv.org/html/2501.09237v1) | 2025-01-17 | 用共享服务端分段与中间量压缩联合控制端端内存和无线代价；2 + 2 + 1 = 5 | 标准完成 | 仅报告：分类任务和无线仿真特定方案。 |
| [Task Vectors in In-Context Learning: Emergence, Formation, and Benefit](https://arxiv.org/html/2501.09240v1) | 2025-01-17 | ICL 中任务向量的自然局部性不稳定；可用辅助损失固定训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：从零训练的小模型和合成任务，非一般预训练机制证明。 |
| [Acc-SpMM: Accelerating General-purpose Sparse Matrix-Matrix Multiplication with GPU Tensor Cores](https://arxiv.org/html/2501.09251v1) | 2025-01-17 | 通过亲和重排、格式与负载均衡给不规则稀疏矩阵匹配 Tensor Core；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定图矩阵和设备上的内核实验。 |
| [Clone-Robust AI Alignment](https://arxiv.org/html/2501.09254v1) | 2025-01-17 | 控制近重复选项的密度，避免标准正则 MLE 的特定偏好估计漂移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：偏好模型定理与受控算例，不是 LLM RLHF 结果。 |
| [Delayed Fusion: Integrating Large Language Models into First-Pass Decoding in End-to-end Speech Recognition](https://arxiv.org/html/2501.09258v1) | 2025-01-17 | 延迟候选评分以减少 LLM 调用，并处理不相同的 token 边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LibriHeavy 和所测 ASR beam/LM 配置。 |
| [A Study of In-Context-Learning-Based Text-to-SQL Errors](https://arxiv.org/html/2501.09310v1) | 2025-01-17 | 生成错误和修复误改分别计数，不能只看修复成功；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定 SQLite benchmark 的正确性检查经验。 |
| [Rational Tuning of LLM Cascades via Probabilistic Modeling](https://arxiv.org/html/2501.09345v1) | 2025-01-17 | 将级联模型置信度依赖纳入阈值优化，而非逐模型独立调校；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定模型池与相对成本的离线阈值结果。 |
| [PICE: A Semantic-Driven Progressive Inference System for LLM Serving in Cloud-Edge Networks](https://arxiv.org/html/2501.09367v1) | 2025-01-17 | 云端提纲和边缘并行扩写，是不同于模型切分的分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有任务失配的限定测试床结果。 |
| [Boosting Performance of Iterative Applications on GPUs: Kernel Batching with CUDA Graphs](https://arxiv.org/html/2501.09398v1) | 2025-01-17 | 把展开批量的 CUDA Graph 创建和回放成本分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：迭代内核图的分账证据，不是 LLM serving 测量。 |
| [MoE²: Optimizing Collaborative Inference for Edge Large Language Models](https://arxiv.org/html/2501.09410v1) | 2025-01-17 | 在能耗与延迟约束下选完整小模型及设备，不是 token-level MoE；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测边缘设备、模型和约束。 |
| [FASP: Fast and Accurate Structured Pruning of Large Language Models](https://arxiv.org/html/2501.09412v1) | 2025-01-17 | 关联矩阵行列裁剪、恢复剩余权重，改变稀疏结构；2 + 1 + 2 = 5 | 标准完成 | 仅报告：工具运行与质量，不是线上加速指标。 |
| [Stream-HLS: Towards Automatic Dataflow Acceleration](https://arxiv.org/html/2501.09118v1) | 2025-01-17 | 跨 FPGA kernel 联合选择并行、流水和循环顺序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定 HLS 算子与 FPGA 对照。 |
| [Embodied Scene Understanding for Vision Language Models via MetaVQA](https://arxiv.org/html/2501.09167v1) | 2025-01-17 | 将具标记 QA 接到闭环模拟，补独立的行为评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真和离线 QA，不是驾驶安全验证。 |
| [UVRM: A Scalable 3D Reconstruction Model from Unposed Videos](https://arxiv.org/html/2501.09347v1) | 2025-01-17 | 位姿标注缺失时用多视角弱监督回收静态 3D 表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定的静态重建路径。 |
| [Pruning for Sparse Diffusion Models based on Gradient Flow](https://arxiv.org/html/2501.09464v1) | 2025-01-17 | 渐进软掩码与梯度流约束改变预训练扩散模型的剪枝路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定 DDPM 与 MAC/FID 估算。 |
| [AnyStory: Towards Unified Single and Multiple Subject Personalization in Text-to-Image Generation](https://arxiv.org/html/2501.09503v1) | 2025-01-17 | 将多主体表示的编码与空间注入路由拆开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部图像编辑质量与定性反事实。 |
| [Merging Models on the Fly Without Retraining: A Sequential Approach to Scalable Continual Model Merging](https://arxiv.org/html/2501.09522v1) | 2025-01-17 | 只依赖滚动合并状态做投影及缩放，改善顺序 checkpoint 的干扰取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同基座 CLIP-ViT 合并实验。 |
| [AdaFV: Accelerating VLMs with Self-Adaptive Cross-Modality Attention Mixture](https://arxiv.org/html/2501.09532v1) | 2025-01-17 | 在进入 LLM 之前综合问题相关性和显著性删视觉 token；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测前缀、视觉任务与压缩档位。 |
| [Overshoot: Taking advantage of future gradients in momentum-based stochastic optimization](https://arxiv.org/html/2501.09556v1) | 2025-01-17 | 将梯度采样移到动量外推点，区别标准与 Nesterov 动量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限优化器与任务对照。 |
| [Atleus: Accelerating Transformers on the Edge Enabled by 3D Heterogeneous Manycore Architectures](https://arxiv.org/pdf/2501.09588v1) | 2025-01-17 | 通过非易失与脉动阵列异构分工覆盖 Transformer 推理和 LoRA 微调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：综合与周期级仿真，不是芯片结果。 |
| [Managed-Retention Memory: A New Class of Memory for the AI Era](https://arxiv.org/html/2501.09605v1) | 2025-01-17 | 由权重/KV 生存期反推出非对称读写和 retention 需求；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 扩展层级](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) 的介质寿命与验证边界。 |
| [Beyond Reward Hacking: Causal Rewards for Large Language Model Alignment](https://arxiv.org/html/2501.09620v1) | 2025-01-17 | 针对指定无关因素正则化奖励不变性，检验偏差与效用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定因素与实验效应，非自动因果发现。 |
| [Weight for Robustness: A Comprehensive Approach towards Optimal Fault-Tolerant Asynchronous ML](https://arxiv.org/html/2501.09621v1) | 2025-01-17 | 异步 worker 的时间差与错误更新要分别处理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：防御聚合的受限理论与小规模实验。 |
| [CarMem: Enhancing Long-Term Memory in LLM Voice Assistants through Category-Bounding](https://arxiv.org/html/2501.09645v1) | 2025-01-17 | 对偏好记忆设类别边界，分开抽取、维护和检索；2 + 1 + 2 = 5 | 标准完成 | 仅报告：车辆助手的合成数据与误差边界。 |
| [The Heap: A Contamination-Free Multilingual Code Dataset for Evaluating Large Language Models](https://arxiv.org/html/2501.09653v1) | 2025-01-17 | 以已知公开训练语料的重叠标记构造可审计的评估人口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：覆盖已知数据集的去重，不证明绝对无污染。 |
| [Robin: a Suite of Multi-Scale Vision-Language Models and the CHIRP Evaluation Benchmark](https://arxiv.org/html/2501.09672v1) | 2025-01-17 | 短答指标不能覆盖开放长答的多条件质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型套件与评价协议的局部盲区。 |
| [Mitigating Hallucinations in Large Vision-Language Models via DPO: On-Policy Data Hold the Key](https://arxiv.org/html/2501.09695v1) | 2025-01-17 | 用原策略输出与修正对比，使偏好对更接近参考策略；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 VLM 和数据构造的局部证据。 |
| [Practical Continual Forgetting for Pre-trained Vision Models](https://arxiv.org/html/2501.09705v1) | 2025-01-17 | CVPR 2024 的 GS-LoRA 家族重要修订：新增 few-shot/缺类设定与 prototype 监督；不重复评分 | 深入完成 | 仅报告：指定视觉任务的扩展协议与代理结果，不证明隐私删除。 |
| [Enhancing Lexicon-Based Text Embeddings with Large Language Models](https://arxiv.org/html/2501.09749v1) | 2025-01-17 | 合并冗余子词词表为可裁剪、可组合的稀疏表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定语言模型与静态检索对照。 |
| [OmniThink: Expanding Knowledge Boundaries in Machine Writing through Thinking](https://arxiv.org/html/2501.09751v1) | 2025-01-17 | 用概念池参与下一轮检索扩展，区分信息覆盖与写作表现；2 + 1 + 2 = 5 | 标准完成 | 仅报告：开放写作的有限评价与未闭合总预算。 |
| [Towards Understanding Extrapolation: a Causal Lens](https://arxiv.org/html/2501.09163v1) | 2025-01-17 | 稠密和稀疏机制变化的外推可识别性约束不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：潜变量假设与限定视觉试验的证据。 |
| [Mono-Forward: Backpropagation-Free Algorithm for Efficient Neural Network Training Harnessing Local Errors](https://arxiv.org/html/2501.09238v1) | 2025-01-17 | 局部分类目标可改变训练和推理负载，不等价原 FF；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型 MLP/CNN 的指定受控对照。 |
| [Confidence Estimation for Error Detection in Text-to-SQL Systems](https://arxiv.org/html/2501.09527v1) | 2025-01-17 | 用模板与查询长度变化检验选择性拒绝，分别报告风险、覆盖与错拒漏判；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 schema、查询类型与校准设置。 |

## 4. 证据与知识整合

### [PatchedServe: A Patch Management Framework for SLO-Optimized Hybrid Resolution Diffusion Serving](https://arxiv.org/html/2501.09253v1)

§4–6 把跨请求可合批的单位从整图缩到 patch，通过偏移记录和算子补齐边界；patch 复用、剩余时间估计和 deadline 选择是额外机制，不是把图像切开就有加速。估算不能按时的请求可能被丢弃。§8 与 Fig. 11、优化分析比较 SDXL/SD3，默认 FP16、50 步、单 H100 80GB，混合 512/768/1024 等分辨率 Poisson 负载、max batch 16，SLO 取单独执行时间 5×；COCO/DiffusionDB 子集用于验图质，表 2 的 SD3/DiffusionDB FID 比原版差。NIRVANA 对照用减少步数模拟，并非同实现实测；不采用其总体领先幅度，也不外推给其他负载、生产 SLO 或 LLM serving。现阶段仅保留该扩散服务取舍。

### [To Retrieve or Not to Retrieve? Uncertainty Detection for Dynamic Retrieval Augmented Generation](https://arxiv.org/html/2501.09292v1)

§4–6、表 1–2 用暂拟下一句的多次生成估计不确定性后选择是否调用检索。实验固定 `davinci-002`、PyTerrier BM25 和 2WikiMultihopQA，25 题先选信号、75 题重测且各跑三次。25 题 Eccentricity 的局部优势在 75 题不能解读成持续胜出：Always Retrieve 的 F1 更高、检索调用近两倍，Jaccard 则偏向更少调用。生成候选也花钱，未证明相对便宜 BM25 的端到端延迟或费用优势，故只报告该检索频次/质量折中。

### [Aligning Instruction Tuning with Pre-training](https://arxiv.org/html/2501.09368v1)

§2–3 在嵌入空间估计 SFT 与可访问预训练语料的覆盖差异，再用 Qwen2.5-72B-Instruct 改写欠覆盖样本、评分并与原指令混合。表 1–3 比较 OLMo、MAP-Neo、Pythia 的原始 SFT 与差集方案，并在 OLMo 做不同选材和同分布改写控制；结果支持覆盖选材可补充简单扩大/改写指令池，但不是没有 teacher 或数据配比贡献。嵌入密度只是代理，不认证新能力从哪里产生或能在未公开训练料模型中复现。当前页所示 v2 提交虽为本日 UTC，但在本窗后续公告批次，不纳入本日 v1。

### [Vision-Language Models Do Not Understand Negation](https://arxiv.org/html/2501.09425v1)

§3–5、Fig. 3–5 与表 1 分别比较 COCO/HardNeg-Syn 的原始与否定检索、COCO/VOC2007/MSR-VTT 等的四选一否定条件；多种 CLIP 在含否定的条件下失分，扩大 CLIP 并不稳定补上。对比补入否定 caption 后，否定检索可改善；仅这种训练并没有解决 MCQ，新增对比选择训练是不同干预。保留的是给定 joint-embedding 家族/测试协议的失效证据，不推出全部 VLM、任意否定语义，也不采用医疗子集或医疗结论。

### [Authenticated Delegation and Authorized AI Agents](https://arxiv.org/html/2501.09674v1)

§3–4 的防御设计把用户身份、Agent 身份、资源侧授权与审计关联分开，将可审计约束用于实际授权，并在人类审核范围内吸收自然语言意图。§5 明示重复授权摩擦、身份提供方依赖及隐私代价，自然语言的可靠性与资源方能否执行约束仍是前提。证据是协议兼容与权限建模方案，不是互操作实测、标准采纳或安全保证；不采纳攻防复现和操作细节。

### [Inference-Time Scaling for Diffusion Models beyond Scaling Denoising Steps](https://arxiv.org/html/2501.09732v1)

§2–5、Fig. 1–2、表 1–3 将扩散前向预算分解为每候选去噪步和初始噪声/中间路径的搜索预算。比较 SiT-XL 256×256 ImageNet 类条件和 DrawBench 文本条件的结果，能支持受限设置有比只加步数更划算的区间；优劣随任务、验证器和搜索而变。§4.1 与附录 B 显示逐样本过度优化验证器可提高 Precision 却降低 Recall；NFE 不是包括验证器、并行与显存的实测服务成本。仅报告条件性的预算选择。

### [Learnings from Scaling Visual Tokenizers for Reconstruction and Generation](https://arxiv.org/html/2501.09755v1)

§2.3、§3 的 Fig. 2、5–9 把连续 latent 的元素总数与 encoder/decoder 参数量分开。在 256p 扫描中，提升 latent 容量通常有利于重建，但大通道未必有利于固定训练配置的 class-conditional DiT-L；扩 encoder 的收益弱，扩 decoder 对重建有效而对生成混合。§4 的 ImageNet/COCO 和 UCF-101 不同评价只在各自协议下比较。重建 rFID 不能替代生成 gFID，不由此给其他 tokenizer/生成器定一条普适缩放规律。

### [A Non-autoregressive Model for Joint STT and TTS](https://arxiv.org/html/2501.09104v1)

§II 让可分别接收文本和语音的非自回归模型学习配对任务和未配对重建，推理时将初步输出反馈重做。表 I–II 的 LJSpeech、LibriTTS、LibriSpeech 对照中，仅 joint STT/TTS 的 TTS 退于专用基线；加任务与迭代后 STT 改善，TTS 部分分数接近或优于基线但可懂度未同比改善。§IV 只验证英语，额外迭代不能当免费并行，也不支持两任务天然互补。

### [Rethinking Post-Training Quantization: Introducing a Statistical Pre-Calibration Approach](https://arxiv.org/html/2501.09107v1)

§2、§4 以权重分布与离群分组构造伪信号，在不看真正标定语料时提供一个量化起点。§6 表 3–4 对比 LLaMA 的 3/4 bit 与 RTN、GPTQ、AWQ、SpQR 等，评估 WikiText2/C4 perplexity 和指定零样本任务；不同模型与 bit 下并非全面胜出，表 1 的代码评测只说明当次数据集依赖。权重直方图相近不保证函数不变；不采用鲁棒部署保证或 GPU serving 结论。

### [Gradient Descent Converges Linearly to Flatter Minima than Gradient Flow in Shallow Linear Networks](https://arxiv.org/html/2501.09137v1)

§3–5、定理 1–2 比较同起点下一个输入、一个输出的二层线性平方损失中离散 GD 与连续 gradient flow：在定理的初始化与步长区间，离散动力可趋向较低范数和 sharpness 的极小点，且存在明确线性收敛的条件；较大步长不等于更快。没有对深层非线性、随机梯度或实用 batch 提供同一保证。

### [Guiding Retrieval using LLM-based Listwise Rankers](https://arxiv.org/html/2501.09186v1)

§3 的 SlideGar 在 listwise 窗口之间交替使用初始排序和高排位文档的图邻居，不要求独立 pointwise 分数。§4–5 表 1–3 在 MS MARCO/TREC DL19–22、BM25 或 TCT 初排和多种重排器，保持窗口/调用数与排序预算，初排较弱时召回改善更明显，强初排收益较小。查询路径额外耗时估计不代表构建/维护 corpus graph 的总成本，也不证明提高 RAG 最终答案率。

### [Split Fine-Tuning for Large Language Models in Wireless Networks](https://arxiv.org/html/2501.09237v1)

§III–VI 用设备/服务器分段、共享服务器侧段与并行设备支路，传递压缩的激活/梯度并把模型位置/压缩与快速带宽调度拆开。§VIII 表 II 实际用 ViT-base 86M，在 CIFAR100、Tiny-ImageNet 的 IID/non-IID 设置比较 FL LoRA、SL 及压缩变体，有相近分类正确率下的仿真通信延迟取舍。无线链路与设备模型是仿真，不能当真实手机端或语言模型在线实测。

### [Task Vectors in In-Context Learning: Emergence, Formation, and Benefit](https://arxiv.org/html/2501.09240v1)

§3 的从零训练回归/偏移任务分开测正常 ICL 与注入提取向量，发现输入形式、深度及层选择可改变可搬运信号，弱向量不代表没有 ICL。§4 Fig. 5–6 把指定位置的任务表示额外纳入训练损失，对照正常 meta-ICL；§5 GINC/RegBench 仍为受控语法任务。该干预证明某些表示可训练成局部可读，不等于普通 LLM 的任务向量总是单点、独立或因果唯一。

### [Acc-SpMM: Accelerating General-purpose Sparse Matrix-Matrix Multiplication with GPU Tensor Cores](https://arxiv.org/html/2501.09251v1)

§3 的亲和重排提高 tile 有效非零，BitTCF 打包、重叠数据传输和按稀疏度均衡是不同成本。§4 图 7–9、15 在图 benchmark 矩阵与 RTX 4090/A800/H100 下比较 cuSPARSE 等及消融；矩阵结构、feature dimension、硬件决定所见收益，重排/格式准备需单列并依复用摊销。通用 SpMM kernel 对照不是 LLM 端到端性能或结构剪枝收益。

### [Clone-Robust AI Alignment](https://arxiv.org/html/2501.09254v1)

§2–4 的成对比较模型与度量空间下，向一处添加近重复选项会改变学习问题的样本权重，常规正则 MLE 有反例；相似性体积加权在作者条件下给出稳健性。§5 的 Fig. 3–4 按预设主题和人口合成偏好比较原始/克隆样本，而非训练实际 LLM 或真人偏好端到端 RLHF。对相似度、分布与跨主体效应须再验证。

### [Delayed Fusion: Integrating Large Language Models into First-Pass Decoding in End-to-end Speech Recognition](https://arxiv.org/html/2501.09258v1)

§III 将 beam 中部分候选打分挪到延迟触发点，得以按目标 LLM 分词重组并合批。§IV 表 I–III 对照 LibriHeavy 的 CTC prefix 与 CTC/attention、OpenLLaMA/Mistral、领域模型 shallow fusion 和 N-best rescoring；部分设置下词错率更低、评分次数可减少，固定或初步最短假设触发有不同 WER–RTF 工作点。表 III 同 LLM 的 shallow 需要为它重训 ASR tokenizer 对照，不能归因于同一 ASR 配置的一项开关。

### [A Study of In-Context-Learning-Based Text-to-SQL Errors](https://arxiv.org/html/2501.09310v1)

§3/§4 在 Bird/Spider 中对了四种 ICL 方案与多个修复对照，归纳语法、schema、逻辑、数据与 gold 等不同责任，并对本来正确的查询受误改单独计数。§5 的当日 v1 系统称 MapleRepair，表 5–7 支持给定评测中分流修复改善正确性，测试数据本身的 gold 错误影响判断；未验证写入、授权或数据库安全，报告不记录攻击流程和可执行有害 SQL。

### [Rational Tuning of LLM Cascades via Probabilistic Modeling](https://arxiv.org/html/2501.09345v1)

§3 需要模型置信度校准及可近似的 Markov-copula 依赖结构，才能连续优化退出阈值。§4 图 5–6/表 7 的 v1 比较 5 种 Llama 尺寸的 26 条级联与自适应网格搜索，成本–错误面积通常更好但并非每项；拟合、输入分布漂移与外部报价会改变结果。优化阈值耗时并非在线推理延迟；不把当前版的其他基线或结论回填至 v1。

### [PICE: A Semantic-Driven Progressive Inference System for LLM Serving in Cloud-Edge Networks](https://arxiv.org/html/2501.09367v1)

§II–IV 用云大模型写提纲、边端小模型并行扩展并由系统选择/拼接，节省的是部分云端生成而不是原模型合法 token 的等价变换。§V 表 II–IV 在四 Jetson AGX Orin 与云端四 A100、Llama/Qwen 设置评平均端到端延迟和回答质量；表 III 的小模型配置端到端未优于纯云，数学等需连贯递进的任务不总受益，网络与调度也影响效果。不同模型共同答题且评估条件受限，不给生产 SLO 或通用质量保证。

### [Boosting Performance of Iterative Applications on GPUs: Kernel Batching with CUDA Graphs](https://arxiv.org/html/2501.09398v1)

§III–IV 把固定迭代展开成静态图并重复提交，显式分开建图/上传、回放及普通 kernel launch。向量乘 skeleton 每配置测十次，图 3–6 指出构图及内存增长抵消过大的展开粒度；图 9 换 Grace-Hopper 后测得另一平台条件。可借鉴的是 launch/replay 分账，不采用科学计算任务结论，不宣称动态 LLM decode 可套同样批大小或收益。

### [MoE²: Optimizing Collaborative Inference for Edge Large Language Models](https://arxiv.org/html/2501.09410v1)

§III–V 分开训练完整小模型变体的门控和按约束选择设备/模型集合，输出协作不是单模型内专家稀疏激活。§VI 表 II–IV 用 4 bit Qwen2.5 3B/7B、Orin/RTX 4090 与 MMLU，在给定延迟/能耗预算下比较子集后多数投票、随机等。紧预算时可选集合和收益受限，不能由优化假设证明现场网络可达到全局最优。

### [FASP: Fast and Accurate Structured Pruning of Large Language Models](https://arxiv.org/html/2501.09412v1)

§3 把相邻投影的输入列/输出行绑定，按激活相关 salience 筛掉，再补偿剩余权重；对 Q/K 裁剪采取保留分支。§4 表 1–6 的 OPT/LLaMA、WikiText2 搭配 128 条长 2048 的标定样本，比较 perplexity、零样本与剪枝耗时，Q/K 变体质量变差。部分基线耗时为 A100 报告值，而 FASP 为 RTX 4090；剪枝成本不能替代真实解码的延迟/显存测量。

### [Stream-HLS: Towards Automatic Dataflow Acceleration](https://arxiv.org/html/2501.09118v1)

§2–3 说明各 kernel 单独调快不必改善跨级 steady-state：MLIR 数据流规范化后联合选循环顺序、并行度和流式连接；缓冲读写顺序不相容时不能当 FIFO 替换。原文评价包括标准 HLS 算子、Transformer 算子和框架对照，支持给定 FPGA 资源/设计空间中全图联合考虑，不支持泛化为部署 LLM 的加速。Zenodo 的作者 artifact 属不同事件，不能当更早技术全文（[核验](../_sources/daily-20250118/DISCOVERY.md)）。

### [Embodied Scene Understanding for Vision Language Models via MetaVQA](https://arxiv.org/html/2501.09167v1)

§3–5 从标注场景转换对象级问答，以 Set-of-Mark 将文字引用绑定图像区域，再用具身仿真测试连续决策。表 1–2 区分 grounding、模拟和真实图像上的问答迁移，闭环实验另看行为；不能以离线分数改善替代部署安全。原场景数据与模拟监督均有约束，也没有实车闭环验证。

### [UVRM: A Scalable 3D Reconstruction Model from Unposed Videos](https://arxiv.org/html/2501.09347v1)

§3 Fig. 2–3 将无外部位姿输入的视频帧聚合，tri-plane 解码静态对象，训练时用合成伪视图和预训练扩散模型的 SDS 约束。§4 区分 G-Objaverse、CO3D、消融与真实视频示例，比较支持弱监督能为某些无 pose 输入重建提供信息。不等同于没有位姿假设、一般动态世界的持续状态和可控制预测，生成先验也会影响重建。

### [Pruning for Sparse Diffusion Models based on Gradient Flow](https://arxiv.org/html/2501.09464v1)

§II–III 在剪枝中逐步软化掩码并以梯度变化选择参数。表 I–II 的 CIFAR-10、CelebA-HQ、LSUN、DDPM 默认 100-step sampler、目标稀疏 0.5 对比已有剪枝与软/渐进/判据消融。FID 与参数/MAC 的取舍支持给定训练路径，额外渐进更新需预算，未测同硬件 kernel 端到端降时。

### [AnyStory: Towards Unified Single and Multiple Subject Personalization in Text-to-Image Generation](https://arxiv.org/html/2501.09503v1)

§3 明确区分 ReferenceNet/CLIP 参考表征与按实例局部限制的注入条件；§4 Fig. 3–6 的 SDXL 样例分别看细节遗漏、主体混合和路由结构消融，显示某些多主体图不宜对所有位置等权注入。空间路由与训练开销另计，样例和局部消融不认证任意主体数量、布局或线上效率。

### [Merging Models on the Fly Without Retraining: A Sequential Approach to Scalable Continual Model Merging](https://arxiv.org/html/2501.09522v1)

§3–5 在新任务模型按序到达时，用投影消减已合并更新方向上的干扰，再自适应设尺度，不需要把所有 checkpoint 同时保留和重训练。§6 表 1、Fig. 5–7 在同基座的 CLIP-ViT 分支，比较顺序版 Task Arithmetic/Ties-Merging 的准确率与 backward transfer；阈值、模型和顺序均影响结果。模型驻留数不等总合并算力或恒定显存，不推出异构 LLM 可无损合并。

### [AdaFV: Accelerating VLMs with Self-Adaptive Cross-Modality Attention Mixture](https://arxiv.org/html/2501.09532v1)

§3–4 先验证文字对齐和纯视觉显著性分别会保留什么，再在进 LLM 前按样本混合选择视觉 token。§5 表 1–5 比较 LLaVA-NeXT 等多模态评测和压缩条件，POPE 与 TextVQA 的消融表明两种信号作用不同，不能用一个判断覆盖任务。token 预算下降还要付排序/对齐，所得质量和速度不能外推到其他图片尺寸、视频或硬件。

### [Overshoot: Taking advantage of future gradients in momentum-based stochastic optimization](https://arxiv.org/html/2501.09556v1)

§2、§4 的新点是以外推位置计算当前梯度，而非真正获得将来 minibatch。§5 的 SGD/Adam 变体和 CM/NAG/Adam/Nadam 对照覆盖小型视觉模型与 GPT-2 的 LoRA 文本分类等，作者以收敛步数与独立泛化评估；固定超参对照仍不能隔离不同优化器各自最佳调参，步数不替代时间或大模型预训练成本。

### [Atleus: Accelerating Transformers on the Edge Enabled by 3D Heterogeneous Manycore Architectures](https://arxiv.org/pdf/2501.09588v1)

§III–V 分配预训练权重到 ReRAM、在脉动阵列执行适合的训练/推理操作，用片上网络和 TSV 表达跨层传输。评价覆盖约 110M–560M Transformer、SQuAD/SWAG/WikiText 与 rank-32 LoRA；综合以及 SCALE-Sim、NeuroSim、BookSim2 依假设计周期/能耗，预训练权重先映射而非常态冷启实测。只保留设计折中，不采用指标幅度或芯片可用性推断。

### [Managed-Retention Memory: A New Class of Memory for the AI Era](https://arxiv.org/html/2501.09605v1)

§2–4 和 Fig. 1 区分模型权重的低频整体写入、KV 的寿命和较频繁写入，用读带宽、密度、耐久及留存估算讨论可改变的内存设计点。耐久是 workload 估算，部分条目是技术潜力而非完整芯片实测，不能推出所有缓存可迁移或商用 HBM 替代。[INFER-GPU-MEMORY Ch54 扩展层级](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复) 已按静态权重实际执行次序和动态 KV 生命周期定 placement，明确写入耐久及保留 HBM/host 回退，且区分模拟、介质实寿命与 SLO；本论文不需要新增上述论点。

### [Beyond Reward Hacking: Causal Rewards for Large Language Model Alignment](https://arxiv.org/html/2501.09620v1)

§3–4 在指定无关变量的分组/反事实假设下加 MMD 等正则，不是从任意观察数据自动发现因果因素。§5 表 1–3 在半合成偏好与概念偏差数据上对比常规奖励后 PPO，并保留图 3 正则强度与效用的取舍。若无关性或分组错误，可能抹掉真正相关的偏好；不由实验给部署公平或全面对齐保证。

### [Weight for Robustness: A Comprehensive Approach towards Optimal Fault-Tolerant Asynchronous ML](https://arxiv.org/html/2501.09621v1)

§2–4 把各 worker 较迟的输入放在同一异步模型中，以加权稳健聚合抑制异常与迟到权重失衡。表 1 的常数界依赖扰动/错误比例及目标假设；§5 只比较给定失衡训练设置下的测试准确率，并不认证任意延迟或大规模异步 LLM 训练。仅采防御侧稳健性边界，不记录攻击构造。

### [CarMem: Enhancing Long-Term Memory in LLM Voice Assistants through Category-Bounding](https://arxiv.org/html/2501.09645v1)

§3 将偏好限制在可查的层次类别，再将重复/矛盾维护和上下文检索分开。§4–5 的合成多会话语料分别验抽取、维护、检索；类别外不抽取可能是期望行为也会漏掉真实需求，不能简单视为缺陷或单一正确率。此设计未认证生产隐私合规、真实长期偏好或行业可用性。

### [The Heap: A Contamination-Free Multilingual Code Dataset for Evaluating Large Language Models](https://arxiv.org/html/2501.09653v1)

§II–IV、表 II–III 区分采集筛选、同集去重和对指定公开代码集的 exact/near duplicate 标记，便于按已知数据来源生成评估人口。允许从许可元数据和去重规则查证公开覆盖，而未核任意私有训练数据、语义近重复或数据使用权；题名不能当无污染保证。本文没有给下游模型提升或全面安全结论。

### [Robin: a Suite of Multi-Scale Vision-Language Models and the CHIRP Evaluation Benchmark](https://arxiv.org/html/2501.09672v1)

§3–5 控制 Robin 套件的语言/视觉骨干尺寸，对比 GQA/TextVQA 的短答提示与自然输出，以及字符串、模型、人工评估的分歧（Fig. 3–4）。CHIRP 的 104 项合成图开放问答用人工与模型成对评分，没有穷举 190 种配对（§6、Fig. 5）；它补的是长答细分准则，不将提示长度变化泛化为 judge 奖励啰嗦，也不能由所选配对或受限套件宣布普适正确。

### [Mitigating Hallucinations in Large Vision-Language Models via DPO: On-Policy Data Hold the Key](https://arxiv.org/html/2501.09695v1)

§3–4/Fig. 3 从原模型输出开始，用 GPT-4V 对错误做受限修改，再做参考策略相容处理；表 1–3 的 LLaVA-1.5-7B 对照包含回答对的概率/KL 表象和 AMBER、Object-Hal 等效果。修正器、数据筛选和训练目标一起变化，数值优势不是所有收益均由 on-policy 或“少数据”造成；原模型输出错误、错误检测和生成能力须各自验收。

### [Practical Continual Forgetting for Pre-trained Vision Models](https://arxiv.org/html/2501.09705v1)

重要修订：[CVPR 2024 原文 §4](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhao_Continual_Forgetting_for_Pre-trained_Vision_Models_CVPR_2024_paper.pdf#page=3) 已有 FFN 上的组稀疏 LoRA、保留/遗忘双损失及持续设置；此次 `2501.09705v1` 自述扩刊，非新家族。只采 §III–IV 新的 few-shot/缺类设置与 prototype 约束：将遗忘类的输出移离其 prototype、保留类拉近，和原始 GS-LoRA 一同控制选择。表 I–III 及后续缺类对照显示 GS-LoRA 在少样本有过拟合，prototype 提供替代监督，但依赖可用 prototype、冻结基座和设置的类别顺序。低遗忘类识别不等价训练记录或表征不可恢复。对比 [TRAIN-LORA 的保留/遗忘边界](../../../../books/part-04-training-system/30-lora.md)，这次新增的是指定视觉标签下的监督协议，现有书稿的低秩更新与独立保留回归原则不变，未写入。

### [Enhancing Lexicon-Based Text Embeddings with Large Language Models](https://arxiv.org/html/2501.09749v1)

§3 用词嵌入聚类收缩 vocabulary，并比较双向注意力/池化来做稀疏词组得分；§4 表 1–2 和图 3 的 MTEB、AIR-Bench 评不同维度，稀疏与稠密组合可改善局部检索，但并不在每个子任务统一胜出。聚类可能丢掉稀有 distinctions，静态 nDCG 不等同索引内存、线上成本或 RAG 质量。

### [OmniThink: Expanding Knowledge Boundaries in Machine Writing through Thinking](https://arxiv.org/html/2501.09751v1)

§2–4 将长文检索过程改为扩展信息树和持续反思概念池，再生成提纲及文本。WildSeek 与既有框架比较中增加知识密度代理，并分别评连贯性等指标；该观察依赖信息来源、评估代理与生成/检索预算，有更多信息不等同真实、原创或所有长任务可靠。仅保有限工作流对照。

### [Towards Understanding Extrapolation: a Causal Lens](https://arxiv.org/html/2501.09163v1)

§3–4 在分离稳定与变化因素的潜变量生成模型中，按稠密/稀疏变化给出不同的外推可识别性条件：稠密时要求给定光滑性与幅度约束，稀疏时依赖存在足够的未变观测和可识别结构。§5–6 的合成数据、图像 corruption/TTA 分别核可识别性启示与算法改动，表 1–4 不把现实小样本实验等同定理。不能从单目标样本的特定理论结果推出任意分布外泛化或基础模型部署保证。

### [Mono-Forward: Backpropagation-Free Algorithm for Efficient Neural Network Training Harnessing Local Errors](https://arxiv.org/html/2501.09238v1)

§2–3 的 v1 在各层用局部分类监督，去掉 FF 的正负输入循环；仍有局部梯度和额外投影，并非无训练反传操作。§4 表 2–5、Fig. 3 对比小型 MLP/CNN 上的 BP、FF、FA、DFA；同架构的 FF 比较限可用的 MLP 设置，内存及耗时对照依任务和 batch，不能归因只来自目标替换，也不是现代 LLM 训练结果。后续题名及分解分析不回填 v1。

### [Confidence Estimation for Error Detection in Text-to-SQL Systems](https://arxiv.org/html/2501.09527v1)

§3–5 在 PAUQ/SPIDER 的跨数据库、长度与模板变化中结合熵和选择性分类器，对照 T5、Llama 3 等生成器、阈值、混合模型和校准。非医疗切片的风险、覆盖、错拒和漏判须分别计数；模板/长度变化会使拒绝器退化。不把另一案例库 RQ4 的错误类型检出方向搬进 PAUQ/SPIDER，也未证明真实数据库执行安全。

## 5. 缺口与下一步

以下为**本窗终态保留项**，不用于正面证据、Books 或无遗漏断言，也不支持性能或安全保证。取得相应原件再定点重开。
- 指定隔离：`SRC-TENCENT-HUNYUAN` 入口及 Google/OpenReview `FDruZlKWUb` 家族不查询、不重试、不找替代。待限制解除且取得允许的当窗原始清单/同一正文公开日期再定点重开，不计零命中或本窗覆盖。
- [FAST 2501.09747](https://arxiv.org/abs/2501.09747v1)：arXiv 包络限定当窗，但 [同核心作者发布](https://www.pi.website/research/fast) 标 2025-01-16 且无可证时区，不足以归属首次公开自然日；须取得原页具时区发布字段或作者具公开时间的同正文原公告。不进入候选和 Books。
- [Physics-IQ 2501.09038](https://arxiv.org/abs/2501.09038) 与 [VideoWorld 2501.09781](https://arxiv.org/abs/2501.09781v1)：联合日期分别跨 BJT 01-16～17 和 01-17～20，后者 Seed 目录标 01-16 但并非相应正文的发布时间。两项都需恢复含该 ID 的原始日段或可限定 BJT 的同正文作者公开记录；只重开对应两项，不用会议归档/目录或提交时间代替。
- [ComplexFuncBench](https://github.com/zai-org/ComplexFuncBench)：首两条 commit 落窗但不证当时 public，论文 arXiv `2501.10132` 的公告包络在 01-20 BJT（窗外）。缺 01-17 已公开该 artifact 的 release record、官方发帖或带可靠时间的确认；只重开 artifact 事件。
- [arXiv cs.LG 原页回放](https://web.archive.org/web/20250123161906id_/https://arxiv.org/list/cs.LG/recent) 导航给出 01-17 日段分页，但该分页未归档；不能覆盖所有未登记、跨日、延后、修订或 cross-list 事件。只有恢复该日的原公告/原始列表才补对应主题、分页或已知候选；不重扫年月。已查但不够用的目录、样本和防御证据边界见 [发现记录](../_sources/daily-20250118/DISCOVERY.md)。
- OpenAI、Anthropic、Meta、百度 ERNIE 与 MiniMax 的历史当天目录未恢复（实际入口、邻近边界在 §2）。如取得某一源的具时区原始公告或当日目录，只开对应发布及该日；当前不据辅助检索宣称该源无命中。

## 6. 复核

复核者：`/root`（独立于本日作者 `/root/jan18_author`）

结论：通过

分四组复核全部 44 家族的准入、精确版本证据和 Books 判断。回抽教材、专项体育/医疗、既有模块组合、接口愿景以及后版明确更正的 retention 层；不把分层排除抽查写成全量读审。改正 PatchedServe 的拒绝请求和 FID 反向结果、扩散 verifier 的 Precision/Recall 分歧、PICE 小模型配置、ViT-base 无线仿真、两个 v1 标题、CHIRP 配对条件和 SQL 检出的证据人口。GS-LoRA 为同家族重要修订，只采实际新增设置和机制，不重复评分。

终验核对 14 个每日来源和实际检查停点、Google 目录标签与 arXiv 公告证据的差别、日期跨界、限制隔离及书稿处置。Ch54 已说明读取、留存和耐久边界，无 Books 写回；未恢复日档不视为覆盖通过。V3 机器校验通过，仅作结构检查。
