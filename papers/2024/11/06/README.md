# Daily Research — 2024-11-06

**规范：** V3
**窗口：** 2024-11-05 ～ 2024-11-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:55:44+08:00

## 1. 结论

异构训练的两个预算不应绑定：快卡可处理更多样本，却不一定有更多显存保存训练状态。Cephalo 将 local batch 与状态分片分开；已把保持全局梯度权重、层内累积和 host 卸载的取舍整合到 [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#variable-length-batch-让并行计划成为-runtime-state)。同一天的推理研究也表明，低精度或卸载的收益取决于实际负载：在线解码的 GPU/CPU 流水、边缘 MoE 的专家缺页和连续批量化是三种不同的瓶颈，不能共用一个加速倍率。

本窗按 arXiv 官方公告日期归档，不用提交时间或晚出的会议版本换算归属。项目范围内共纳入 36 个去重家族，4 项深入、32 项标准审阅；Books 处置为 2 项整合、17 项已有覆盖、17 项仅报告。终审补入了长缓存前缀下轮转 Q（而非 KV）的机制，实写在 Ch43，并通过独立写后复核。结果均是作者证据，未复现实验，不以宽榜条目数估算项目召回率。

## 2. 来源覆盖

实际查询、各入口的停止位置及代表性排除见 [发现记录](../_sources/daily-20241106/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)；限 11-03～11-07 的模型、训练和评估，核 [SimpleQA 10-30](https://openai.com/index/introducing-simpleqa/) 及 [RBR 07-24](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards/) 原发；当期 RBR preprint 不是首次。 | 已检查 | 当前索引不是逐日存档，仅支持当窗主题检索。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和定日 Claude 发布；[3.5 系列公告](https://www.anthropic.com/news/3-5-models-and-computer-use) 为 10-22，[Haiku Bedrock 可用公告](https://aws.amazon.com/about-aws/whats-new/2024/11/anthropics-claude-3-5-haiku-model-amazon-bedrock/) 标 11-04，系供应渠道变化。 | 已检查 | 日期按原页口径；无当窗新机制依据。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research](https://research.google/pubs/)；模型/训练/推理/多模态的定日域查询及官榜线索；按约定跳过单一暂停家族。 | 已检查 | 仅限可读的主题入口与定点公告，不是历史逐日目录。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 和窗口相邻的 Llama/系统研究；11-04 的[开放模型应用更新](https://about.fb.com/news/2024/11/open-source-ai-america-global-security/)不是新模型机制，[Llama 3.2 原发](https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/) 09-25。 | 已检查 | 搜索不是 FAIR 全量历史目录。 |
| SRC-QWEN | [Qwen 博客](https://qwenlm.github.io/blog/)；[Qwen2.5](https://qwenlm.github.io/blog/qwen2.5/) 09-19 与 [Coder 系列](https://qwenlm.github.io/blog/qwen2.5-coder-family/) 11-12 确认两侧发布；不把同日论文使用 Qwen 权重当成团队新发。 | 已检查 | 无。 |
| SRC-DEEPSEEK | [DeepSeek 新闻](https://api-docs.deepseek.com/news/news1120/) 的 2024 年相邻条目，[V2.5](https://api-docs.deepseek.com/news/news0905/) 09-05，[R1-Lite-Preview](https://api-docs.deepseek.com/news/news1120/) 11-20。 | 已检查 | 无。 |
| SRC-MOONSHOT | [开放平台历史变更](https://platform.kimi.com/blog/posts/changelog)、[官方 GitHub](https://github.com/MoonshotAI) 长上下文、Agent 和模型公开的 11 月初定日检索。 | 已检查 | 仅限可读变更与仓库；未用第三方叙述定日期。 |
| SRC-TENCENT-HUNYUAN | 用户暂停该来源及其不可分关联材料；未定向查询、未使用其材料。 | 受阻 | 用户授权范围明确排除，不是网络故障；仅明确恢复后复查。 |
| SRC-ZAI | [官方研究目录](https://www.zhipuai.cn/zh/research) 和 [WebRL 作者库](https://github.com/THUDM/WebRL) 定点匹配；AutoGLM 产品露出与 arXiv 系统正文区分。 | 已检查 | 当前目录首屏止于 2025 年 12 月；旧材料以作者原文与日公告确认。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 定点查模型、训练、生成及 World Model；[视频模型泛化论文索引](https://seed.bytedance.com/en/public_papers/how-far-is-video-generation-from-world-model-a-physical-law-perspective) 跳回 arXiv。 | 已检查 | 索引展示 11-04 日期，不是可独立验证早发全文的原件；只以本窗官榜记论文事件。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术入口](https://ernie.baidu.com/blog/zh/)、[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 定日查漏、[同期千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月)。 | 受阻 | 千帆当日兼容性更新没有披露新增模型或系统机制，旧 ERNIE 研究档仍未恢复。 |
| SRC-XIAOMI-MIMO | [MiMo 首代官方仓库](https://github.com/XiaomiMiMo/MiMo) 的首代发布记录在 2025 年 4 月。 | 不适用 | 目标日尚无该注册模型发布入口。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog) 技术入口和 [MiniMax-AI](https://github.com/MiniMax-AI) 定日的长上下文、架构、生成及 Agent 检索；[Video-01 官方公告](https://www.minimax.io/news/Video-01) 的页面日期不在窗口。 | 已检查 | 仅限可读技术入口及定点原发。 |
| SRC-ARXIV | [2024-11-05 官方 CS 公告存档](https://web.archive.org/web/20241105041750id_/https://arxiv.org/list/cs/new)，按注册 12 类与系统主题交叉缩窄，跨类按 ID 去重；仅有具体信号才查修订。 | 已检查 | 完整的是公告页面，不是对宽榜每项做审阅；发表源时间/授权限制见 §5。 |
| SRC-OPENREVIEW | 由少数会议录用备注触发，仅定点核 [GNS](https://openreview.net/forum?id=S7THlpvH8i)、[DynaMath](https://openreview.net/forum?id=VOAMTA8jKu)、[WebRL](https://openreview.net/forum?id=oVKEAFjEqv) 的同事件先后；不扫描会议或其他来源家族。 | 受阻 | forum 日期/公开元数据端点遇验证或超时；正文及官方会议公开阶段的口径分别记录，具体待证见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [AutoGLM: Autonomous Foundation Agents for GUIs](https://arxiv.org/html/2411.00820v1) | 2024-11-05 | 从直接预测坐标转为单独验收语义计划与视觉定位；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78 §视觉定位的候选、缩放与校正](../../../../books/part-07-agent/78-tool-calling.md#视觉定位的候选缩放与校正) |
| [Cephalo: Harnessing Heterogeneous GPU Clusters for Training Transformer Models](https://arxiv.org/html/2411.01075v1) | 2024-11-05 | 异构 DP 的训练状态容量与处理样本数分开预算，同时保持同步更新；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 §Variable-length Batch](../../../../books/part-04-training-system/36-distributed-training.md#variable-length-batch-让并行计划成为-runtime-state) |
| [Context Parallelism for Scalable Million-Token Inference](https://arxiv.org/html/2411.01783v1) | 2024-11-05 | 长前缀可复用时，轮转新 Q 并归还分段归一化统计，比轮转驻留 KV 更合算的条件发生变化；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-PREFILL` [Ch43 不少算的放置与顺序](../../../../books/part-05-inference-system/43-prefill.md#不少算也能改变数据放置与执行顺序) |
| [NEO: Saving GPU Memory Crisis with CPU Offloading for Online LLM Inference](https://arxiv.org/html/2411.01142v1) | 2024-11-05 | 将部分请求的 decode attention 与 KV 同放 CPU，用非对称子批覆盖关键路径；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56 §Heterogeneous Offload](../../../../books/part-05-inference-system/56-inference-scheduling.md#heterogeneous-offload-必须同时预算-preemption-与-state-transfer) |
| [HOBBIT: A Mixed Precision Expert Offloading System for Fast MoE Inference](https://arxiv.org/html/2411.01433v1) | 2024-11-05 | 允许低贡献的 expert miss 使用低精度版本，把搬运时延换成独立质量预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 §Storage 成为显式权重层级](../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级) |
| [“Give Me BF16 or Give Me Death”? Accuracy-Performance Trade-Offs in LLM Quantization](https://arxiv.org/html/2411.02355v1) | 2024-11-05 | 同模型族配对质量与部署负载，看到同步/连续批的最优格式可以改变；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 §量化验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [Adaptive Caching for Faster Video Generation with Diffusion Transformers](https://arxiv.org/html/2411.02397v1) | 2024-11-05 | 跨去噪步复用随视频变化及运动程度调整，而不是固定复用节拍；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 §Cache 误差](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#cache-误差是沿生成轨迹演化的状态) |

| [Adaptive Dense Reward: Understanding the Gap Between Action and Reward Space in Alignment](https://arxiv.org/html/2411.00809v1) | 2024-11-05 | 用 pivot 子序列把偏好信号从整条/逐 token 之间改为可变粒度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：标注与训练联合验证，不固化阈值 |
| [DynaMath: A Dynamic Visual Benchmark for Evaluating Mathematical Reasoning Robustness of Vision Language Models](https://arxiv.org/html/2411.00836v1) | 2024-11-05 | 按源题全变体通过计量环境扰动鲁棒性，与独立题均分分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评估切片实例，不新设统一指标 |
| [GWQ: Gradient-Aware Weight Quantization for Large Language Models](https://arxiv.org/html/2411.00850v1) | 2024-11-05 | 比较梯度与二阶等敏感度读数，以少量校准选择需要保高精度的权重；2 + 1 + 2 = 5 | 标准完成 | 仅报告：保小样本校准的工作点，非默认量化方式 |
| [Next-Token Prediction Task Assumes Optimal Data Ordering for LLM Training in Proof Generation](https://arxiv.org/html/2411.00863v1) | 2024-11-05 | 相同推理中间量的训练位置决定因果 mask 能否给后续计算提供监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控任务中的序列化反例 |
| [MESS+: Energy-Optimal Inferencing in Language Model Zoos with Service Level Guarantees](https://arxiv.org/html/2411.00889v1) | 2024-11-05 | 路由由请求质量预测和跨请求质量预算共同决定，而非只看模型或平均榜单；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双模型与代理反馈的调度实例 |
| [LIBMoE: A Library for comprehensive benchmarking Mixture of Experts in Large Language Models](https://arxiv.org/html/2411.00918v1) | 2024-11-05 | 同一 upcycling 协议下平均算法接近，中途 checkpoint 又会改变结论；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部视觉训练的对照，不给通用算法排序 |
| [Provenance: A Light-weight Fact-checker for Retrieval Augmented LLM Generation Output](https://arxiv.org/html/2411.01022v1) | 2024-11-05 | 以紧凑 NLI 代独立生成式 judge，显式保留 chunk 与多跳聚合区别；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 §输出一致与内部风险信号不等于实际支持](../../../../books/part-07-agent/76-rag.md#输出一致与内部风险信号不等于实际支持) |
| [Privacy Risks of Speculative Decoding in Large Language Models](https://arxiv.org/html/2411.01076v1#S6) | 2024-11-05 | 推测解码文本等价仍需独立验收流式外部信号的机密性；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [How Effective Is Self-Consistency for Long-Context Problems?](https://arxiv.org/html/2411.01101v1) | 2024-11-05 | 多候选投票不能代替按证据位置验收的长上下文检索；3 + 1 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) |
| [Fast and Memory-Efficient Video Diffusion Using Streamlined Inference](https://arxiv.org/html/2411.01171v1) | 2024-11-05 | 同轴算子分组后延迟重组，才把切分转化为真正显存峰值收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 U-Net 空间/时序算子与特定采样预算 |
| [HEXA-MoE: Efficient and Heterogeneous-aware MoE Acceleration with ZERO Computation Redundancy](https://arxiv.org/html/2411.01288v1) | 2024-11-05 | 按真实路由组织算子，减少补零与中间驻留，再按拓扑选并行方式；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 §从布局边界到 Expert 执行计划](../../../../books/part-04-training-system/36-distributed-training.md#从布局边界到-expert-执行计划) |
| [Adaptive World Models: Learning Behaviors by Latent Imagination Under Non-Stationarity](https://arxiv.org/html/2411.01342v1) | 2024-11-05 | 把隐含环境变化与单次观测状态分开，后验条件再进入 imagined dynamics；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 §条件与支持域](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#条件与支持域先判定预测在回答什么) |
| [Scaling Laws with Hidden Structure](https://arxiv.org/html/2411.01375v1) | 2024-11-05 | 有限分解结构而不只参数量，改变拟合及采样复杂度解释；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分布、表征与假设受限的理论/合成证据 |
| [Sample-Efficient Alignment for LLMs](https://arxiv.org/html/2411.01493v1) | 2024-11-05 | 当反馈昂贵时选择高信息量比较对，而非只优化训练后的奖励；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 §在线反馈的采样预算](../../../../books/part-04-training-system/31-rlhf.md#在线反馈的采样预算应由-epistemic-uncertainty-驱动) |
| [Enhancing LLM Evaluations: The Garbling Trick](https://arxiv.org/html/2411.01533v1) | 2024-11-05 | 用随机扰动难度曲线检验选择题饱和与选项内隐提示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可用于受控诊断，未形成跨评测通用协议 |
| [Know Where You're Uncertain When Planning with Multimodal Foundation Models: A Formal Framework](https://arxiv.org/html/2411.01639v1) | 2024-11-05 | 将感知错误与给定感知的规划风险分治，决定重观察或改计划；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26 §主动风险/交回控制](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#embodied-abstention-必须由可观测风险触发并交回控制权) |
| [EcoAct: Economic Agent Determines When to Register What Action](https://arxiv.org/html/2411.01643v1) | 2024-11-05 | 只在需要时装载工具 schema，平衡多轮注册与输入 token；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ToolBench 负载的 context 成本对照 |
| [Thinking Forward and Backward: Effective Backward Planning with Large Language Models](https://arxiv.org/html/2411.01790v1) | 2024-11-05 | 在可逆问题上翻转问题再正向解，用任务搜索结构而非提示方向选择方案；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可逆问题与有限生成预算工作点 |
| [SALSA: Soup-based Alignment Learning for Stronger Adaptation in RLHF](https://arxiv.org/html/2411.01798v1) | 2024-11-05 | 比较更换 KL 参考模型与仅调 KL 权重的差别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同底座参考点变换与有限 judge 收益 |
| [FaaSTube: Optimizing GPU-oriented Data Transfer for Serverless Computing](https://arxiv.org/html/2411.01830v1) | 2024-11-05 | GPU 直接承接中间数据并按链路调度，以缩短工作流的数据依赖尾部；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 serverless GPU 拓扑、P99 统计定义 |
| [Align-SLM: Textless Spoken Language Models with Reinforcement Learning from AI Feedback](https://arxiv.org/html/2411.01834v1) | 2024-11-05 | 用语义而不是转写 PPL 标记音频 continuation 的偏好；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 §声学、词面与语义](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#声学词面与语义是不同对齐目标) |
| [Scalable Efficient Training of Large Language Models with Low-dimensional Projected Attention](https://arxiv.org/html/2411.02063v1) | 2024-11-05 | 用同维与近等参数基线判断低秩约束应放 attention 还是全网；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定架构、训练 token 与模型规模的布局对照 |
| [Regress, Don't Guess -- A Regression-like Loss on Number Tokens for Language Models](https://arxiv.org/html/2411.02083v1) | 2024-11-05 | 在交叉熵外让数字 token 的预测损失理解数值距离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：T5 数字编码和数据域的训练目标对照 |
| [Training on the Test Model: Contamination in Ranking Distillation](https://arxiv.org/html/2411.02284v1) | 2024-11-05 | 验证黑盒老师的测试集污染可以穿过蒸馏传到学生；3 + 1 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 §教师选择](../../../../books/part-04-training-system/29-sft.md#教师选择先固定数据与最终产物) |
| [Sparsing Law: Towards Large Language Models with Greater Activation Sparsity](https://arxiv.org/html/2411.02335v1) | 2024-11-05 | 以相同 PPL 损失预算衡量激活稀疏，才可比较 FFN 激活和宽深比；2 + 1 + 2 = 5 | 标准完成 | 仅报告：MiniCPM 类模型的拟合和剪除条件 |
| [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning](https://arxiv.org/html/2411.02337v1) | 2024-11-05 | 失败生成课程解决任务供给，replay/KL 约束另处理 rollout 分布变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 §从固定任务到可验证课程](../../../../books/part-04-training-system/31-rlhf.md#从固定任务到可验证课程) |
| [DeeR-VLA: Dynamic Inference of Multimodal Large Language Models for Efficient Robot Execution](https://arxiv.org/html/2411.02359v1) | 2024-11-05 | 连续控制用候选动作一致性提议早退，分别约束平均与峰值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CALVIN/示例机器人的计算质量工作点 |
| [How Far Is Video Generation from World Model: A Physical Law Perspective](https://arxiv.org/html/2411.02385v1) | 2024-11-05 | 分开已见分布、成分新组合与域外初态，避免好看视频替代动力学验证；3 + 1 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 §可控视频世界与可执行环境模型](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#可控视频世界与可执行环境模型必须保持边界) |
| [Adaptive Length Image Tokenization via Recurrent Allocation](https://arxiv.org/html/2411.02393v1) | 2024-11-05 | 依据内容与误差递归分配 image token，而非向所有图像给统一长度；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 §固定预算先分配信息责任](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定预算要先分配信息责任再选择具体-token) |

## 4. 证据与知识整合

### [AutoGLM: Autonomous Foundation Agents for GUIs](https://arxiv.org/html/2411.00820v1)

v1 §2.2 将高层动作及控件的语义指代与观测定位分工，§3.1–3.2 分开报封闭 Web/Android benchmark。VAB-WebArena-Lite 为人工核验的 165 题子集，55.2% 单次与 59.1% 允许二次尝试不是相同预算；报告含联合系统及环境训练，不能将总差额全归接口。10 月产品公告不作为正文同核证据，11-05 官榜才是本文证据面。Ch78 已区分基于原截图改写控件描述、grounder 产坐标、绑定观测及最终动作；本次不为旧产品再写同一契约。不使用真实站点的运行做法或授权外的自动化原型。

### [Cephalo: Harnessing Heterogeneous GPU Clusters for Training Transformer Models](https://arxiv.org/html/2411.01075v1)

v1 §2.1 的两个自由度是 rank 的样本数与 FSDP 权重/梯度/优化器状态分片；均值规约时 `N·b_i/B` 权重恢复全局样本梯度，同一参数版本仍只提交一次更新。§2.2、Fig. 4 的分层累积是同一 FSDP unit 先过多个 microbatch，每 pass 共用参数 gather，代价是多批 activation/gradient 驻留、CPU staging、跨设备同步和较小 microbatch 的利用率。§4.1–4.4、Fig. 7：全精度 Adam，语言序列 512，与异构两节点环境/受测模型绑定；compute-only 在较大 batch OOM，mem-only 受小 microbatch 限制。不能推出 bitwise 等价、任意拓扑或训练质量。已整合于 Ch36 中变长 batch 加权段之后、batch profile 段之前：变长用有效 token 权重，状态 owner 与目标/提交边界分账。后来 [ACM 原刊](https://doi.org/10.1145/3721145.3730418) 标 2025-08-22，不改归属。

### [NEO: Saving GPU Memory Crisis with CPU Offloading for Online LLM Inference](https://arxiv.org/html/2411.01142v1)

v1 §3.1–3.2、Fig. 3–5：选中的请求让 decode attention 与 KV 一起留在 host，prefill attention 和线性层仍用 GPU；安排 GPU-only 与 hybrid 两子批重叠，估计 CPU 带宽/算力超载或 GPU-only 已足够就不用异构计划。§5.1–5.2、5.5、Fig. 6/10 和 Table 1 覆盖 Llama-2-7B、Llama-3.1-8B/70B、T4/A10G/H100、Poisson 到达及生成/摘要负载；容量最紧的 T4 受益更大，极低负载相近，CPU 规格与 NUMA 会明显改收益，不外推通用 P95/成本，部署量化与生产并发适用性未建立。Ch56 已以实际依赖、带宽与同轮调度开销来判断异构执行，Ch45 的冷端就地聚合承担对应 KV 状态路径；报告保留 NEO 的线上对照，书稿不重复添例。

### [HOBBIT: A Mixed Precision Expert Offloading System for Fast MoE Inference](https://arxiv.org/html/2411.01433v1)

v1 §3.2–3.4 用门控贡献代理为 miss 选高/低精度权重，并以层间预取与按序列缓存减少搬运。门控高分不是实际专家产出，使用低精度改变了算术而非只换驻留。§5.1–5.5、Table 2–3/Fig. 14/16 是 RTX 4090 离散 PCIe 与 Jetson AGX Orin 统一内存、Mixtral/Phi-MoE、作者配置的本地请求对照；GSM8K/TruthfulQA 的小幅变化不能认证任意任务等质，页缺失/Q4 类 baseline 与统一内存压力要分别计价。Ch54 已在权重层级段用按专家贡献读取低位、分开命中和搬运的实际分支覆盖这一取舍。

### [“Give Me BF16 or Give Me Death”? Accuracy-Performance Trade-Offs in LLM Quantization](https://arxiv.org/html/2411.02355v1)

v1 §3.1–3.2、§4、§5 Tables 5–6 对 Llama 3.1 Instruct 8B/70B/405B 分别核 BF16、W8A8-FP、W8A8-INT、W4A16-INT。学术得分接近、开放式评测和生成一致性是三份证据；W8A8-INT 在个别规模依赖校准改法，评分接近也不是输出逐 token 等价。作者 vLLM 同步单请求多由 W4A16 获得较优性价比，异步连续批在受测高端 GPU/中大型模型又可由 W8A8 占优。比较以 Table 5–6 的模型/GPU/负载、可行并行度与所用 GPU 费率为限；不用报价重推今天的成本，不从固定实验推 SLO。Ch49 已要求低比特 kernel 绑定硬件/batch，并在量化验收小节区分均值、逐例一致性与分布漂移。

### [Adaptive Caching for Faster Video Generation with Diffusion Transformers](https://arxiv.org/html/2411.02397v1)

v1 §3–4.3 复用的是 DiT block residual，不是缓存 token KV 或跳过整个采样器；局部变化率给刷新间隔，MoReg 用运动代理对复杂片段加强计算。§5.1–5.4、Fig. 6 及 Table 2 分开质量/延迟、参考及无参考指标、有限人评与并行通信；Open-Sora 720p/2s、指定采样步和阈值的加速不保证别的视频时长、分辨率、运动或并发仍等质。极端节拍下参考指标已有退步。Ch24 已明确把 drift 传入当前轨迹、阈值/重算/prompt 回归绑定配置，而不是给近似缓存无损资格。

### [Adaptive Dense Reward: Understanding the Gap Between Action and Reward Space in Alignment](https://arxiv.org/html/2411.00809v1)

v1 §3.1–3.2/§4、Fig. 5/Table 1：先检测 pivot，再把奖励映到信息密度不均的 span；比固定 step 的数学推理假设更灵活。Qwen2-7B-instruct，PRM800K/HelpSteer 及各自的 online PPO/DPO/拒采样，三个标注者加 GPT-4 打分。与整条奖励比较揭示粒度取舍；动态参考、RM 与筛样共同作用、不是跨任务对齐保证，故只保留对照。

### [DynaMath: A Dynamic Visual Benchmark for Evaluating Mathematical Reasoning Robustness of Vision Language Models](https://arxiv.org/html/2411.00836v1)

v1 §3.2–3.3/§4、Tables 2–3：501 个程序化种子，各 10 道具体题，平均答对和组内全部答对分别统计。开放与闭源模型的正确率在组合同约束下明显更低；人类参照只每个种子抽一次，不能直接同表比 worst-case。随变体数量、难度、图形扰动和答案抽取规则重验；不是普遍数学推理能力标尺。

### [GWQ: Gradient-Aware Weight Quantization for Large Language Models](https://arxiv.org/html/2411.00850v1)

v1 §3.1–3.2/§4、Tables 8–9：在 backward 中按梯度大小定位敏感权重，一小部分保 FP16，其余低比特。Llama-2/Falcon/Mistral 与 Qwen-VL，PPL/准确率对照 GPTQ、AWQ、SPQR；同一模型的若干 RedPajama 样本校准 PPL 接近，未证明域移、代价最优或 kernel 对所有设备有净益。梯度生成、混精处理和端到端成本仍需另算，不写成一条固定百分比经验。

### [Next-Token Prediction Task Assumes Optimal Data Ordering for LLM Training in Proof Generation](https://arxiv.org/html/2411.00863v1)

v1 §3.2/§4.3/§5/§8：把同类演算步骤按依赖关系改写后，在 Gemma-2B、Llama-2-7B 的命题证明/乘法里，前置有效中间监督的配置训练更容易；与只改样本出现顺序不同。存在训练从零的有限条件且未重复，不能给一般 CoT 排序的最优性；报告把结果限定到任务的结构与可见前缀。

### [MESS+: Energy-Optimal Inferencing in Language Model Zoos with Service Level Guarantees](https://arxiv.org/html/2411.00889v1)

v1 §2.1–2.3/§3、Table 1：质量约束以时间平均定义，在不知本次真实分时用小模型估计，并消耗探索成本；TinyLlama 1.1B/Llama-2-13B 翻译及摘要使用各自代理指标。固定能耗权重增大可实际违反质量目标，对照含随机调度，不能将能耗倍率或 SLA 角色提升为每请求/任意流量保证。现有机制的具体受测工作点留在报告。

### [LIBMoE: A Library for comprehensive benchmarking Mixture of Experts in Large Language Models](https://arxiv.org/html/2411.00918v1)

v1 §3.2/§4.1–4.3/Table 2：用固定的视觉–语言训练管线比较五种 MoE 实现、三个模型、11 个 zero-shot 任务。均分接近且部分中间 checkpoint 优于训练结束，足以警告避免只报末态；受 LLaVA 风格 upcycling、数据规模、保留检查点和多任务均分影响，未构成全量预训练的 router 优劣定论。

### [Provenance: A Light-weight Fact-checker for Retrieval Augmented LLM Generation Output](https://arxiv.org/html/2411.01022v1)

v1 §3.2–3.3/§6–7、Tables 1/4：相关性筛候选，成对判断 query+answer 与 chunk 的蕴含，再按多跳场景加权汇总。TRUE 数据中只部分优于较大 ANLI，对多跳单 chunk 的定位不等于跨证据链验证；分数与成本绑定 checker/data/阈值，不签通用真值。Ch76 已把风险代理与实证支持分账并要求证据绑定，不增设通用规则。

### [Privacy Risks of Speculative Decoding in Large Language Models](https://arxiv.org/html/2411.01076v1#S6)

只采防护命题。v1 §1 的安全边界与 §6.1–6.2 Tables 3–4 显示，聚合输出更新、规范传输可观察形态及隔离非公开辅助数据分别处理不同暴露面，但增加首个/后续输出等待或额外字节；作者的受控测量不是对所有终端、代理和流量形态的保密证明。Ch72 的推理时序/负载侧信道边界已将外部可观察行为与本地正确性分开；不引用攻击步骤、参数或复现做法。

### [How Effective Is Self-Consistency for Long-Context Problems?](https://arxiv.org/html/2411.01101v1)

v1 §3.2–3.4/§4.1–4.3、Table 1/Fig. 2：A100-80GB、16-bit、Qwen 2.5/Llama 3.x 3B–8B，默认温度 1、8 次生成聚合；QuALITY 的个别设置小幅改善，NQ-Open 等位置敏感切片并未消除首/末位置优势，文档识别甚至退步。不同预算及提示格式不合并。Ch20 明确多数可一致出错、候选/selector 都要计费，定位到长上下文的已有位置问题，不再把单项反例写成绝对失效。

### [Fast and Memory-Efficient Video Diffusion Using Streamlined Inference](https://arxiv.org/html/2411.01171v1)

v1 §4.1–4.3/§5.1–5.4，Fig. 4 区分切 feature 和将同类算子连续留在切片上执行，两者都需要才避免每个算子后聚齐所有激活；跨步复用另行估值。SVD/SVD-XT、AnimateDiff 的生成规格与消费卡受限；切片/重组开销和 Step Rehash 近似的质量边界不能合并成 DiT 的无损提速。

### [HEXA-MoE: Efficient and Heterogeneous-aware MoE Acceleration with ZERO Computation Redundancy](https://arxiv.org/html/2411.01288v1)

v1 §4.1–4.4/§5.1–5.3、Figs. 4–5/9：token 分组/索引让算子读取同一个专家权重，减少重复中间结果；data-centric 与 model-centric 受通信/工作集约束，异构权重以设备测得能力分配。受测 Swin-MoE 训练和两种机器配置不能外推 LLM 线上 all-to-all；“zero”非零数据重排或零通信。Ch36 已明确 router、dispatch 布局以及实际专家形状/通信分责。

### [Adaptive World Models: Learning Behaviors by Latent Imagination Under Non-Stationarity](https://arxiv.org/html/2411.01342v1)

v1 §2.2/§3.1–3.3/§4、Figs. 1/3：由近期 observation/action/reward/next-observation 估计 latent task 后验，条件化 dynamics 与行为；对照普通 POMDP 看动力、奖励及二者变化的 RL 模拟切片。近期 FIFO 不必能识别慢漂移或突变真实原因，不能以测得 return 得出真实环境适用。Ch25 已区分条件 channel 与真实状态、失配时的单独干预和校验。

### [Scaling Laws with Hidden Structure](https://arxiv.org/html/2411.01375v1)

v1 §2.1/§3.1–3.2/§4.1：输入输出由未知离散因子分解，输出条件依赖只连局部子集。比较近似容量与合成抽样下的神经网络拟合，统计复杂度的乐观项是特定假设下的推断而非真实语言定律；有限 MLP、离散配对分布和已知造数因子不批准自然文本 scaling 指数。

### [Sample-Efficient Alignment for LLMs](https://arxiv.org/html/2411.01493v1)

v1 §2/§4–6、Figs. 5–6/Table 1：将选反馈对视作 contextual dueling bandit，用 Thompson 式探索与 preference optimizer 分账。1B/2.8B/6.9B 的模拟 oracle、DPO/IPO/SLiC 对照按 query 数，部分比较并不支持跨所有 optimizer。oracle 赢率不能视作真人反馈、同墙钟、更少 GPU 或后训练对齐保证。Ch31 已给不确定性选择反馈和评估人口迁移的边界。

### [Enhancing LLM Evaluations: The Garbling Trick](https://arxiv.org/html/2411.01533v1)

v1 §2–4/Fig. 1：逐步扰动上下文，同时保留选择项；即便上下文强损伤，候选本身仍可能带有可利用的信号，不能机械拿均匀猜测作唯一底线。NeoSQuAD 九个模型和答案解析规则支持对照曲线，不证明分值变化纯粹来自推理，更不能把损坏文本作为真实分布性能。

### [Know Where You're Uncertain When Planning with Multimodal Foundation Models: A Formal Framework](https://arxiv.org/html/2411.01639v1)

v1 §3.1/§4.1–4.2/§5–6：conformal 校准解释置信，检查已编码的计划满足规范；再观察和数据筛选后微调是两种干预。Carla/受控机器人场景仅支持其规格与校准分布，检查通过不认证真实感知、开放世界或物理安全。Ch26 的实测风险触发、观测质量及控制权边界已承载可采用的职责分离。

### [EcoAct: Economic Agent Determines When to Register What Action](https://arxiv.org/html/2411.01643v1)

v1 §2.2/§3.1–3.4，Table 1 与组合消融：把工具名与完整参数 schema 分开交给 agent，选中才加载后者。ToolBench 多子集含 evaluator 预算；一次批注册有少量省费但部分成功率跌，选择调用也会重读历史。结果不是权限授权机制、全站实时工具可靠性或可移植的固定阈值。

### [Thinking Forward and Backward: Effective Backward Planning with Large Language Models](https://arxiv.org/html/2411.01790v1)

v1 §3–5，Table 2/Figs. 4–5：原问题逆向提示与交换起终点后的正向推理是不同方案；图、Blocksworld、数组三域以最多六次尝试配自验证，增益依瓶颈靠近哪端及动作可逆性而变。翻转不能给不可逆外部动作制造逆变换，自验证也不能替代环境反馈。

### [SALSA: Soup-based Alignment Learning for Stronger Adaptation in RLHF](https://arxiv.org/html/2411.01798v1)

v1 §3.3/§4.1–4.4、Fig. 4：汇合两个同源 SFT 权重作 reference，并与原 reference、不同插值、平均两条 KL 的替代对照比较。Llama2-7B/Mistral-7B/Gemma-2B 与 UltraFeedback 奖励、MT-Bench/Arena-Hard 的有限结果说明参考点也影响可探索区域；须计两次 SFT、调参和 judge，不把权重 soup 当一般兼容保证。

### [FaaSTube: Optimizing GPU-oriented Data Transfer for Serverless Computing](https://arxiv.org/html/2411.01830v1)

v1 §4/§6–7/§9.1–9.2，Figs. 8–11：GPU pool、细粒度 PCIe 带宽控制与 NVLink 路径调度解耦；部分中间状态不必经 host 反复 staging。作者把一组 bursty P99 的 queueing 另排除，测试的是披露节点/负载，不是云服务全链 SLO；迁移、池伸缩与共享链路争用都要计费。

### [Align-SLM: Textless Spoken Language Models with Reinforcement Learning from AI Feedback](https://arxiv.org/html/2411.01834v1)

v1 §3.2–3.4/§5.1–5.7，Tables 1–3：给 speech token continuation 挑偏好对后做 DPO；PPL 选对可改善自身代理分，却在语音继续切片退步；用 Mistral 对转写评分的另一分支，改善 TWIST/SpeechLM 的部分语义指标和有限听评。不意味着通话音质、说话者身份或所有 ASR 错误可豁免。Ch23 已明确声学可懂性、词面转写与任务语义是独立目标。

### [Scalable Efficient Training of Large Language Models with Low-dimensional Projected Attention](https://arxiv.org/html/2411.02063v1)

v1 §3.2/§4.1–4.2/§4.6、Tables 1/4/8：attention-only 的低维投影与 FFN 或两处都投影分开，对照 2.43B LPA、2.49B 近等参和 3.23B 同维基座。观察局部 PPL/训练耗时而非所有任务代表性，未给任意 attention 实现的秩收益或更大规模普遍律。保留参数分配取舍，现状不更改通用原理。

### [Regress, Don't Guess -- A Regression-like Loss on Number Tokens for Language Models](https://arxiv.org/html/2411.02083v1)

v1 §2.1–2.2/§3、Table 1：比较概率加权数值的距离与数字 token 分布的 Wasserstein 距离；用 T5-base、DeepMind 数学问答、内插/外推切片，与既有数字表示/编码路线对照。相近 token 数值损失不保证完整多 token 数字、浮点格式、证明或任意语言模型推理准确，故保留局部归因。

### [Training on the Test Model: Contamination in Ranking Distillation](https://arxiv.org/html/2411.02284v1)

v1 §3–5、Tables 1–2：在受控最坏情形给排序 teacher 注入已知比例的测试监督，再用多个蒸馏方式与未注入情形对照。学生 nDCG@10 可被抬高，跨集合也不能视为天然干净；不估计未披露 API 的实际污染率。Ch29 已把教师来源、生成监督及最终产物的独立评测绑在一起，与数据可追溯及留出测试互补。

### [Sparsing Law: Towards Large Language Models with Greater Activation Sparsity](https://arxiv.org/html/2411.02335v1)

v1 §3.1–3.3/§4.1–4.4：在允许的 PPL 损失下测可舍去的 activation，ReLU/SiLU 与 width/depth 的关系不是只数精确零。该训练规模/数据/fit 非普适趋势；数值可稀疏也不意味着 kernel 形状、元数据和实际服务更快。稳定比较是绑定相同容忍质量的结果。

### [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning](https://arxiv.org/html/2411.02337v1)

v1 §2/§3.1–3.3/§3.7、Fig. 5：失败任务用于训练课程生成，结果监督与 replay/KL 对效果另做有界消融。Llama 3.1/GLM-4 用封闭 WebArena-Lite；成功率不等线上站点、真人偏好或越权安全验证。AutoGLM 报告引用本方法但其独有证据是界面分工，本行只采用课程/策略消融。Ch31 已要求可验证课程、分布/反馈与训练成本分账；不采用可用于真实目标的自动化流程。

### [DeeR-VLA: Dynamic Inference of Multimodal Large Language Models for Efficient Robot Execution](https://arxiv.org/html/2411.02359v1)

v1 §3.1–3.3/§4、Fig. 3/Table 2：多出口用相邻层动作预测差作为继续计算的信号，单模型依 CALVIN 校准阈值，把平均算量、峰值和激活显存各自计价。OpenFlamingo 3B、特定模拟 manipulation 的成功长度与峰值计算不等效真实端侧 P99 控制 deadline，动作差小不认证真实正确。

### [How Far Is Video Generation from World Model: A Physical Law Perspective](https://arxiv.org/html/2411.02385v1)

v1 §2.2–2.3/§3.1–3.3/§4.1–4.2/§5.1–5.5：以同视频建模接口在受控 Box2D/PHYRE 场景分别考察 ID、已见因子新组合与超出训练范围的外推。VAE+DiT 在 ID 逼近模拟器、部分新组合随规模改善，但留出速度区间可呈近邻样例倾向，运动近似与物理因果/可执行 world state 不等价。合成二维形状、初帧条件和对象识别器限制推论；不把反例外推所有真实视频世界模型，也不把该机制评估当 AI for Science。Ch25 已禁止从视频一致性取得控制权和物理正确性。Seed 索引 11-04 的全文指回 arXiv，不另建公开家族。

### [Adaptive Length Image Tokenization via Recurrent Allocation](https://arxiv.org/html/2411.02393v1)

v1 §3–5/Table 3：迭代更新已有 1D latent，再按步追加 token；比较 32–256 候选长度和恒长 TiTok/VQGAN，在 ImageNet100/COCO/WIT 的 L1 重建、FID、探针结果中按场景取舍。长度信号不是任务语义保证，离线 FID 不代表在线首延迟/显存/并行可用。Ch23 已分离给哪些信息分配预算、token 粒度与下游消费者，保留这个分支为可诊断小实验。

### [Context Parallelism for Scalable Million-Token Inference](https://arxiv.org/html/2411.01783v1)

v1 §3.4.1–3.4.3/Algorithms 1–4、§4/Table 3–4/Figure 9 和 Appendix D。Pass-KV 留 Q 在原处、流过各段 KV，可让长全量 Prefill 的分段计算覆盖通信；Pass-Q 保住驻留 KV，传发新进 Q，做一次跨 rank 重排与合并以还原每个请求的结果。需要原支持集、causal mask 和 softmax 分片统计，通信/归约顺序改变不等位级一致。作者在 Llama3 405B H100、CP4（每节点 TP8）、固定 128K 总长改变新进 token 份额，观察到传输重叠与合并成本的相对优势交换；选择启发式的初版未计 All-to-All，Appendix D 单列反例与修正，不能把任一测得的切换点当通用阈值。Ch43 已补实际机制和回退；独立复核因正文一处不等式方向与 Table 4 不符，只采表中条件的相对关系，不采用错误文字或固定阈值。

## 5. 缺口与下一步

- 以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在指定缺失原件或权限可用时重开对应材料或机构切片。
- 归属待证：[GNS](https://arxiv.org/abs/2411.00999v1) 在官榜 #121 是本窗 arXiv 事件，同核 [NeurIPS OpenReview](https://openreview.net/forum?id=S7THlpvH8i) 有更早发布可能；页面与 API 日期未恢复。只接受带可见性/发布日的会议同核原文元数据、同期官方快照或作者日期明确的公开正文；不采用本条的结论或更新书稿，材料到达时只重开 #121。会议录取通知日不是单篇公开日。
- 用户暂停的来源和不可分关联材料本窗不审；机构历史索引的检索限度不用于“无遗漏”判断。未触发其余按需入口，不扫描每周组或 Catchup。

## 6. 复核

首批准入由独立复核者 `/root` 校准：检查具体系统增量、代表性广告应用排除、范围与修订停止点；xDiT 在确认不可分的授权限制后停止。Cephalo 的 Books 写入另实读前后相邻段落，核 local mean、token 权重、分片与优化器提交边界、layer-first accumulation 及 host 代价。

作者侧机器校验：V3 单报告校验通过；42 项时间窗口测试通过；两份新增 Markdown 的本地路径与空白检查通过。机器检查不签发语义验收。

复核者：主任务日级复核（非 `day20241106` 报告作者）。实际写入 Ch36 由 `day20241106` 写后回读，Ch43 新增项及书稿由 `day20241106_audit` 独立回读。

结论：通过

复算本日原榜 757/107/598 条、取目日期与跨列去重，按各条贡献、证据界限和 Books 处置复核 36 个家族。分层抽检早稿 #121、范围 #1/#361、质效混杂 #54/#73、前提较强 #672、分段边界 #864/#865/#1462 及 #1343 的修订信号；不泛化范围外修订。主题漏查样本 #484 实属长前缀下两条精确路径的独立取舍，补入原件、Ch43 和实际对照复核，并对当前窗口内百度兼容日志与可获取的研究目录分开表述。未逐项深读所有标题、排除项或旧版本。V3、Markdown 与差异检查通过；§5 保留历史缺段与用户暂停边界。
