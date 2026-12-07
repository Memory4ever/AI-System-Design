# Daily Research — 2025-05-07

**规范：** V3
**窗口：** 2025-05-06 ～ 2025-05-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:38:50+08:00

## 1. 结论

- 同样的目标不代表同样的测量。把相同译文按整份文档交给 LLM 评委，而不是单句标出错误，能改变错误检出和系统排序；此处可分离**评委能读到的上下文**和**本次必须标注的单位**。Google Research 同日的简化研究则用可读性和 claim 保真两条量尺选择改写，再用独立的随机阅读实验测理解；理解改善不证明保真错误降为零。
- CompleteP 表明深度扩展需要同时核对超参迁移和全层非惰性特征学习；Ch28 已有正文。PipeSpec 把单路 draft–verify 的等待放宽为并行在途状态，另可把中间模型同时用作前级 verifier 和后级 drafter；作者结果是特定硬件与 greedy 配置，不能外推到等算力、任意采样和生产负载。
- 四组 Atom 154 条原始提交命中，去重 142 个提交线索；月页另作有界补漏，不合成“新增量”。本窗验收 59 个入选材料家族（57 篇论文、2 个版本化 API／模型事件），48 项标准审阅，11 项深入审阅。两项增量已写入并验收：Ch28 的同损失算力—墙钟比较与 Ch33 的按梯度尺度代理分配采样。无法确定日期的边缘 arXiv 条目及未恢复的历史官方目录继续隔离，见[日期与筛选记录](../_sources/daily-20250507/RESEARCH_20261122.md)和 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 限定模型、训练和评估；[ChatGPT 发行说明](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 核 May 8 → May 6 → May 1，May 6 仅移动工具菜单归并，未增加或弃用工具；5 月主题限定检索未另得当窗研究。 | 已检查 | Research 当前首页不是完整的历史清单；结论限上述主题与公开入口。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 加 [Newsroom 历史切片](https://www.anthropic.com/news?subjects=alignment) 查 May 7 → May 5 → May 1，API 搜索是 May 7，5 月 5 日科学项目窗外且属暂缓范围；模型、Agent、可靠性查询无 May 6 研究命中。 | 已检查 | 只覆盖可见历史切片和有界主题查询。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 2 页](https://deepmind.google/research/publications/page/2/) 窗口两侧 Jun 1 / May 1；[Google Research 论文目录](https://research.google/pubs/) 做目标日和主题定点检索，[5 月 Blog 月档](https://research.google/blog/2025/05/) 的 May 6 简化文章与 `2505.01980v1` 同家族。追到 [Gemini 变更日志](https://aistudio.google.com/docs/changelog#05-06-2025) May 7 → May 6 → Apr 17，另外有 Gemini 2.5 Pro 05-06 模型端点改指事件。 | 已检查 | 官方选择性目录，不外推所有组织活动。 |
| SRC-META-AI | [AI Research](https://ai.meta.com/research/) 和站点限定 Llama、FAIR、训练与开放模型检索；[LlamaFirewall 原页](https://ai.meta.com/research/publications/llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents/) 标示 Apr 29，不重收；[Publications](https://ai.meta.com/research/publications/) 直开只回不可用提示。 | 受阻 | 缺可列到本窗的 FAIR 官方条目，站点限定搜索不替代目录。 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 指向 [新站](https://qwen.ai/blog)；[Qwen3 原文](https://qwenlm.github.io/blog/qwen3/) 为 Apr 29，官方项目 [News](https://github.com/QwenLM/Qwen3#news) 中 Jul 21 → Apr 29 越过本窗；精确日期和 Qwen3/训练/机制补检只得窗外官方材料或第三方转述。 | 已检查 | 新站动态正文未返回可读日期段，覆盖不超上述历史切片；GitHub commit API 限制，不用未验证的调用证明提交为空。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/) 的研究入口及 [官方 API 新闻历史导航](https://api-docs.deepseek.com/news/news250528/) 的 May 28 → Mar 25 → Jan 20 日期边界，无本窗发行条目；未把第三方 `2505.02390` 的量化研究当官方成果。 | 已检查 | 只覆盖公开研究及该主题的发布历史。 |
| SRC-MOONSHOT | [Kimi 官方博客](https://platform.kimi.com/blog) 历史段 Jul 11 → May 6 → Apr 7；[MoonshotAI](https://github.com/MoonshotAI) 定点比对已有研究，May 6 命中预览 API 公告；不把发布视为新训练报告。 | 已检查 | 官方公告不披露模型训练和内部推理实现。 |
| SRC-TENCENT-HUNYUAN | 本窗保留登记来源；沿用适用的停止范围，未打开官方入口，也未请求替代访问。 | 受阻 | 未核验本窗混元覆盖；仅在批准恢复该来源且可取得合规原始目录时定点重开，不计零。 |
| SRC-ZAI | 首查[智谱 Research](https://www.zhipuai.cn/zh/research)；静态可读日期只到 2025-12-08，尚有“查看更多”；跟查 [GLM-4 官方库](https://github.com/zai-org/GLM-4) 的主要窗口两侧条目 Apr 14 / Jul 2 和[发布说明](https://docs.z.ai/release-notes/new-released)，主题定点查询无本窗原始材料。 | 受阻 | 官方 Research 动态旧页无可用浏览器会话；仓库提交 API 限制，公开项目新闻不能替代研究目次。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[Foundation Blog](https://seed.bytedance.com/en/blog_list/foundation) 和 [官方仓库](https://github.com/ByteDance-Seed) 的相关入口；原文 Seed1.5-Embedding 为 May 12、Seed1.5-VL 为 May 13，定点限定模型、训练、Agent 与系统主题。 | 受阻 | 论文目录从公开入口不能读到本窗日期段；官方 Blog 与仓库只作可核发布与身份补检，不作目录无命中证明。 |
| SRC-BAIDU-ERNIE | 原[文心技术博客](https://ernie.baidu.com/blog/zh/) 跳至当前主页，[中文研究目录](https://ernie.baidu.com/zh/research/) 首批末项 2025-06-30；[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 的 ERNIEKit 首个可见发布为 2025-06；[4.5 报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 文面为 Jun 29，未重归本窗。 | 受阻 | “查看更多”后的旧月份无可用浏览器会话；不能把首批末项当作全目录末项。 |
| SRC-XIAOMI-MIMO | [MiMo 官方 Paper 列表](https://mimo.xiaomi.com/) 八项最早 May 12（MiMo-7B 报告 `2505.07608`），[仓库 Updates](https://github.com/XiaomiMiMo/MiMo#updates) 的 RL 扩展为 May 30，查询时未见当窗技术新增。 | 已检查 | 模型仓库与论文不同事件；不把当前卡的论文链接回写为历史权重发布。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)／[英](https://www.minimax.io/blog) Blog 当页主要可读 2025-10/12，中文页另露出 01-15；[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 转向现有产品；补官方 [GitHub](https://github.com/MiniMax-AI)、[MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) Jan 15、[Speech 02 中文](https://www.minimax.cn/news/minimax-speech-02) May 15 与英文 May 16。 | 受阻 | 中英及 Agent 当期可分页目录不可见；选定原文只定自身事件，不代表完整年代覆盖。 |
| SRC-ARXIV | 官方 Atom 提交粗窗按模型、运行时、Agent、多模态四组跨 12 分类；67、12、41、34 条均返回首批完整页，去重 142 个提交线索，不是当窗公开数。旧档有界补漏、精确 DOI 定日、具名释疑与修订均见[当日侧车](../_sources/daily-20250507/RESEARCH_20261122.md)。 | 已检查 | 约定主题和具名处置已执行；日公告未获的跨窗 ID 不计入候选，不作零命中或完整历史修订断言。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PipeSpec: Breaking Stage Dependencies in Hierarchical LLM Decoding](https://arxiv.org/html/2505.01572v1) | 2025-05-06 | 去掉 draft 的整批等待，用可回滚的异步级联让中间模型同时过滤与提议；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)；精确差异见下 |
| [Don't be lazy: CompleteP enables compute-efficient deep transformers](https://arxiv.org/html/2505.01618v1) | 2025-05-06 | 对齐深度扩展超参还不够，残差参数化同时决定跨深度的非惰性特征学习；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) |
| [Same evaluation, more tokens](https://arxiv.org/html/2505.01761v1) | 2025-05-06 | 把同一批译文从句级重组成文档级，错误检出与系统排序会变；分开设置可见上下文与要求评分的单位；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的配对保义／harness 脆弱性；保留具体译文实验于日报 |
| [LLM-based Text Simplification and its Effect on User Comprehension and Cognitive Load](https://arxiv.org/pdf/2505.01980v1) | 2025-05-06 | 用 claim 增删失真与可读性共同监督 prompt 搜索，再由独立随机试验测理解，而不以开发 judge 自证成功；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的简化量尺及开发反馈、放行证据分权 |
| [Kimi 长思考模型 API 正式发布](https://platform.kimi.com/blog/posts/kimi-thinking) | 2025-05-06 | 预览 API 使解析、输出预算、多轮回放和工具能力要协商，不能只替换模型名便沿用客户端合同；2 + 2 + 1 = 5 | 深入完成 | 仅报告：版本事实与兼容性，非新的内部机制 |
| [Technical Report: Evaluating Goal Drift in Language Model Agents](https://arxiv.org/html/2505.02709v1) | 2025-05-06 | 用中立参照和目标切换把长期任务的持续目标偏移与静态指令服从区分；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75](../../../../books/part-07-agent/75-context.md) 的目标快照、旧轨迹接手与行为检查 |
| [No Other Representation Component Is Needed: Diffusion Transformers Can Provide Representation Guidance by Themselves](https://arxiv.org/html/2505.02831v1) | 2025-05-06 | 用自己较深层、低噪视图作训练目标，减少对另一个冻结视觉表示编码器的依赖；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的内部 EMA 自监督噪声/层级合同 |
| [Always skip attention](https://arxiv.org/html/2505.01996v1) | 2025-05-06 | 等架构中分别撤出 attention/FFN residual，其有效性不能一概而谈，线性化理论关联到特征条件数；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) 的残差身份路径与 Jacobian 分责 |
| [QiMeng-Xpiler](https://arxiv.org/html/2505.02146v1) | 2025-05-06 | 跨硬件 kernel 迁移先由模型提出可分解变换，再用小域符号约束修复，不用编译通过代替计算正确；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的跨后端语义与可验证提案 |
| [Practical Efficiency of Muon for Pretraining](https://arxiv.org/html/2505.02222v1) | 2025-05-06 | 比较同损失的算力—时间前沿，优化器要用更多设备/更大 batch 时，额外 step 成本不能与大 batch 数据效率分开解释；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md) global batch 段的等损失前沿；写后独立复核待 |
| [Optimizing Chain-of-Thought Reasoners via Gradient Variance Minimization in Rejection Sampling and RL](https://arxiv.org/html/2505.02391v1) | 2025-05-06 | 固定共享采样数时，按题估接受率与梯度尺度，改的是每题 rollouts 的分配而非只用平均成功率挑题；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 同一 microbatch 分配的替代分支；写后独立复核待 |
| [Tevatron 2.0: Unified Document Retrieval Toolkit across Scale, Language, and Modality](https://arxiv.org/html/2505.02466v1) | 2025-05-06 | 把共享语料和候选身份分开以减小重复存储，比较检索训练显存与 offload 时间的代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体工具链集成与成本比较，没有新增表示、索引或升级决定 |
| [Ming-Lite-Uni: Advancements in Unified Architecture for Natural Multimodal Interaction](https://arxiv.org/html/2505.02471v1) | 2025-05-06 | 让冻结 AR 理解路径的多尺度 learnable token 作为条件交给可训练 diffusion，生成目标不必接管理解模型；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 区分端到端统一与条件接口；具体多尺度实现留日报 |
| [Gemini 2.5 Pro Preview I/O edition](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-updates/) | 2025-05-06 | 已有带日期的模型 ID 也被服务方自动改指，不能只冻结请求名称就认为基准不变；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) 与版本身份限制，后文分清证据 |
| [Memory-Efficient LLM Training by Various-Grained Low-Rank Projection of Gradients](https://arxiv.org/html/2505.01744v1) | 2025-05-06 | 改梯度投影的分块粒度而非单调调 rank，可在相同压缩维数下改估计与显存取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：梯度块粒度和共享优化器状态仍是单卡、受限内存配方 |
| [HAS-GPU: Efficient Hybrid Auto-scaling with Fine-grained GPU Allocation for SLO-aware Serverless Inferences](https://arxiv.org/html/2505.01968v1) | 2025-05-06 | 请求突发时既可启动副本，也可改变 GPU 的 SM 和时隙 quota；把资源画像纳入两轴扩缩容选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) 的共享语义、实际干扰与重配费用 |
| [RTV-Bench: Benchmarking MLLM Continuous Perception, Understanding and Reasoning through Real-Time Video](https://arxiv.org/html/2505.02064v1) | 2025-05-06 | 以问题时点限制可见流式前缀并分层计基础感知和后续理解；更多采帧未普遍改善；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的时间边界和分层证据 |
| [Learning Local Causal World Models with State Space Models and Attention](https://arxiv.org/html/2505.02074v1) | 2025-05-06 | 低视频/状态重建误差与真实因果边恢复能明显脱钩，用独立已知图和稀疏消融判断预测器；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) 的重建与因果/行动分权 |
| [Interleave-VLA: Enhancing Robot Manipulation with Interleaved Image-Text Instructions](https://arxiv.org/html/2505.02152v1) | 2025-05-06 | 把对象实例的图嵌入指令而不是只换 VLA 大小，使语义指令的对象绑定获得额外可观察支持；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Quantizing Diffusion Models from a Sampling-Aware Perspective](https://arxiv.org/html/2505.02242v1) | 2025-05-06 | 基于采样器的多步误差改变 PTQ／LoRA 的优化对象，不只按单次前向正交设计量化和快采样；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的量化偏差与多步 solver 状态 |
| [Large Language Model Partitioning for Low-Latency Inference at the Edge](https://arxiv.org/html/2505.02533v1) | 2025-05-06 | 以 attention head 与它增长的 KV 一起迁移，较整层放置能重选更细状态粒度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 的活状态布局及迁移账 |
| [ReplaceMe: Network Simplification via Layer Pruning and Linear Transformations](https://arxiv.org/html/2505.02819v1) | 2025-05-06 | 不把跳层限制成 identity：给删除的连续块估计可吸收的线性映射，校准分布决定能否替；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) 的子模块拟合与替换预算分责 |
| [Semantic Probabilistic Control of Language Models](https://arxiv.org/html/2505.01954v1) | 2025-05-06 | 整段语义无法像语法 mask 局部分解；以局部围绕样本的近似分布估条件质量，回写逐 token 选择；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md) 的全序列条件质量代理；可微局部实例留日报 |
| [Restoring Calibration for Aligned Large Language Models](https://arxiv.org/html/2505.01997v1) | 2025-05-06 | 把偏好对齐后的置信度和准确度分开验，达到目标准确度前后分别选校准/联合约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的校准、正确性、阈值分责 |
| [An Empirical Study of Qwen3 Quantization](https://arxiv.org/html/2505.02214v1) | 2025-05-06 | 同一 W4 算法的质量差可随模型规模和任务切片变，不该用一条近无损结论代表全家族；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的 PTQ 对照边界 |
| [EntroLLM: Entropy Encoded Weight Compression for Efficient Large Language Model Inference on Edge Devices](https://arxiv.org/html/2505.02380v1) | 2025-05-06 | 同样的量化整数可以有更短的存储表示；实际推理收益取决于变长解码、内存带宽和解码密度；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的可重建位流、读路径和实际解码成本 |
| [RM-R1: Reward Modeling as Reasoning](https://arxiv.org/html/2505.02387v1) | 2025-05-06 | 令生成式 RM 按每个问题先形成可见 rubric 或参考解，再比较候选；材料不以最终 preference 辅助解释为因果证明；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 的 per-item rubric 与独立 verdict |
| [LLaMA-Omni 2: LLM-based Real-time Spoken Chatbot with Autoregressive Streaming Speech Synthesis](https://arxiv.org/html/2505.02625v1) | 2025-05-06 | 按文本/语音读写块交替组织 decoder；首段延迟和声学质量由同一接口参数牵制；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的语义/TTS/实声时钟 |
| [Knowing You Don't Know: Learning When to Continue Search in Multi-round RAG through Self-Practicing](https://arxiv.org/html/2505.02811v1) | 2025-05-06 | 自采正误探索轨迹训练信息充分性 critic，在停止与继续搜索之间给独立的控制信号；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) 的检索充分性与停止边界 |
| [AutoLibra: Agent Metric Induction from Open-Ended Feedback](https://arxiv.org/html/2505.02820v1) | 2025-05-06 | 让开放反馈映射到轨迹细粒度行为，评估量尺本身也需要覆盖与去冗余检查；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的 feedback→rubric、覆盖与冗余独立核验 |
| [FormalMATH: Benchmarking Formal Mathematical Reasoning of Large Language Models](https://arxiv.org/html/2505.02735v1) | 2025-05-06 | 给形式证明模型正确方向的自然语言解法并不单调提高可执行证明率，需独立验形式化支撑；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的规格与意图、形式执行与解释分责 |
| [TEMPURA: Temporal Event Masked Prediction and Understanding for Reasoning in Action](https://arxiv.org/html/2505.01583v1) | 2025-05-06 | 先用遮去事件的辅助目标学时间前后关系，再学带时间戳的分段对齐，保持事件单位而非只增总帧；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的时间身份与分辨率 |
| [PIPA: A Unified Evaluation Protocol for Diagnosing Interactive Planning Agents](https://arxiv.org/html/2505.01592v1) | 2025-05-06 | 把状态符合、观察对齐、工具效率和最终成功分账，模拟用户本身也要校验不失真；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的环境/harness 和逐阶段验证 |
| [PosePilot: Steering Camera Pose for Generative World Models with Self-supervised Depth](https://arxiv.org/html/2505.01729v1) | 2025-05-06 | 用训练时的深度及姿态约束和重投影来消费指定相机变化，避免把 pose token 当自主可靠几何；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限生成视角控制，未构成未覆盖的 action-conditioned 世界状态 |
| [Efficient Shapley Value-based Non-Uniform Pruning of Large Language Models](https://arxiv.org/html/2505.01731v1) | 2025-05-06 | 以有限相邻层联盟近似层贡献，然后分配不均匀剪枝额度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限估计器补充既有剪枝判断，不给跨层贡献真值或强制分配规则 |
| [Intra-Layer Recurrence in Transformers for Language Modeling](https://arxiv.org/html/2505.01855v1) | 2025-05-06 | 同参数下比较在哪一层内递归，区分有效深度和物理参数深度；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17](../../../../books/part-02-model/17-transformer-layer.md) 的循环共享与实际 FLOP/约束 |
| [A Comprehensive Analysis for Visual Object Hallucination in Large Vision-Language Models](https://arxiv.org/html/2505.01958v1) | 2025-05-06 | 同一系统分开视觉、投影和语言解码故障，要求用本组件的干预而不是一条整体幻觉率找责任；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md) 的编码、跨模态桥和任务解码分责 |
| [What do Language Model Probabilities Represent? From Distribution Estimation to Response Prediction](https://arxiv.org/html/2505.02072v1) | 2025-05-06 | 区分数据源分布、目标世界概率与应该给出的决策响应，三者要求不同输出；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的概率校准与决策效用 |
| [Attention Mechanisms Perspective: Exploring LLM Processing of Graph-Structured Data](https://arxiv.org/html/2505.02130v1) | 2025-05-06 | 同时检查关系利用与视觉化 attention，不用图上有注意力代替模型利用链接；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限合成/节点关系实验，不重写全注意力和消息传递机制 |
| [CrayonRobo: Object-Centric Prompt-Driven Vision-Language-Action Model for Robotic Manipulation](https://arxiv.org/html/2505.02166v1) | 2025-05-06 | 把目标对象 contact pose 和接触后运动阶段显式表示，避免任务条件只给最终图或自然语言；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 的可确认图示接口（含 RoVI） |
| [Parameter-Efficient Transformer Embedding](https://arxiv.org/html/2505.02266v1) | 2025-05-06 | 用确定性 Fourier ID 特征与学习映射共担词嵌入，少每词参数会换取几何和 compute 代价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部小模型的压缩分支，词表重排与碰撞约束未经实际常规语言模型证实 |
| [Demystifying optimized prompts in language models](https://arxiv.org/html/2505.02273v1) | 2025-05-06 | 通过 token 位置/稀有度和干预区分优化 prompt 的可读性与模型实际消费路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部可解释实验，不写可以靠不自然提示取得一般收益的规则 |
| [Invoke Interfaces Only When Needed: Adaptive Invocation for Large Language Models in Question Answering](https://arxiv.org/html/2505.02311v1) | 2025-05-06 | 先定义低成本模型→高成本复核的升级阈值，既要看错误识别也要看真实调用费用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 选择接管者还须校验有益 |
| [SimpleMix: Frustratingly Simple Mixing of Off- and On-policy Data in Language Model Preference Learning](https://arxiv.org/html/2505.02363v1) | 2025-05-06 | 同样总数据量下调 on/off-policy 比例，旧样本的质量仍可与当前 policy 生成互补；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 preference 对照；不从一条混合比例发通用 DPO 配方 |
| [SuperEdit: Rectifying and Facilitating Supervision for Instruction-Based Image Editing](https://arxiv.org/html/2505.02370v1) | 2025-05-06 | 编辑配对的非目标保持与指令区分可由对照监督显式约束，而不必先堆更大图片语言模块；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有 Ch24 编辑与保持性已分责，数据构建配方不当普适机制 |
| [Quantitative Analysis of Performance Drop in DeepSeek Model Quantization](https://arxiv.org/html/2505.02390v1) | 2025-05-06 | 给 671B 完整目标做低位精度切片，区分放入单机与质量退让；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 固定模型与量化配置并验证实际执行 |
| [Unveiling the Landscape of LLM Deployment in the Wild: An Empirical Study](https://arxiv.org/html/2505.02502v1) | 2025-05-06 | 互联网可观测部署中分开传输保护与访问控制失败，不让有 TLS 或面向开发的默认配置免审任何一个；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) 的默认边界、服务鉴权和独立风控门 |
| [Resolving memorization in empirical diffusion model for manifold data in high-dimensional spaces](https://arxiv.org/html/2505.02508v1) | 2025-05-06 | 在精确 empirical score 下用终端短惯性区间保留流形附近的新样本，而不把终端原子记忆当全部神经扩散的必然；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数学机制限经验 score 与光滑流形，不改通用训练或隐私假设 |
| [Recursive Decomposition with Dependencies for Generic Divide-and-Conquer Reasoning](https://arxiv.org/html/2505.02576v1) | 2025-05-06 | 显式把后序子任务绑定到前序产物，并让递归 merge 有机会改错，不能以并行分解替代数据依赖；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控任务上的局部合并机制，不产生通用可靠 planner 结论 |
| [EMORL: Ensemble Multi-Objective Reinforcement Learning for Efficient and Flexible LLM Fine-Tuning](https://arxiv.org/html/2505.02579v1) | 2025-05-06 | 分别优化奖励后在生成时合并每个模型的最后隐状态，目标权衡从一次训练移到聚合决策并非免费；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型 encoder-decoder、单轮定域研究，未达通用多目标策略的证据 |
| [HSplitLoRA: A Heterogeneous Split Parameter-Efficient Fine-Tuning Framework for Large Language Models](https://arxiv.org/html/2505.02795v1) | 2025-05-06 | 客户端分开选切分点与 LoRA rank，按因子块拼接形成各端增量的和，截回本端 rank 是另一个有损接口；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) 的乘积后聚合与异构 rank 再分发 |
| [MUSAR: Exploring Multi-Subject Customization from Single-Subject Dataset via Attention Routing](https://arxiv.org/html/2505.02823v1) | 2025-05-06 | 让单主体样本配对来保持多实体身份，同时独立限制拼图布局偏差与参考归属串漏；2 + 2 + 2 = 6 | 标准完成 | 仅报告：可迁移的是输入条件的局部归属，拼图及双 LoRA 配方先按此任务留存 |
| [R1-Reward: Training Multimodal Reward Model Through Stable Reinforcement Learning](https://arxiv.org/html/2505.02835v1) | 2025-05-06 | 奖励几乎全同会使中心化缩放异动，判分一致性约束处理的是结果和理由矛盾的另一条失败链；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) 组方差与策略比，理由裁决证据限本日报 |
| [Token Coordinated Prompt Attention is Needed for Visual Prompting](https://arxiv.org/html/2505.02406v1) | 2025-05-06 | 视觉 PEFT 不再让所有 patch 平均读取外加 prompt token，而按对应关系选提示集合再约束 attention；2 + 1 + 2 = 5 | 标准完成 | 仅报告：冻结视觉模型上的条件路由例，不新增 token 调度或服务稀疏性主张 |
| [Grounding Task Assistance with Multimodal Cues from a Single Demonstration](https://arxiv.org/html/2505.01578v1) | 2025-05-06 | 同一任务演示中凝视与语音提供不同任务线索；选择 keyframe 不再只是视觉相似度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单次演示的条件选择证据，不把凝视当作可移植意图标注 |
| [Interpreting Multilingual and Document-Length Sensitive Relevance Computations in Neural Retrieval Models through Axiomatic Causal Interventions](https://arxiv.org/html/2505.02154v1) | 2025-05-06 | 词频干预的信号可跨英语/西语/中文重现，而固定 head 身份并未成功定位；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限 bi-encoder 的迁移与反例，不重写检索系统表征规律 |
| [Improving Physical Object State Representation in Text-to-Image Generative Systems](https://arxiv.org/html/2505.02236v1) | 2025-05-06 | 训练物体处于空、缺失等状态时，评估必须分开物体存在与状态符合，通用常识可能反退；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像条件的局部状态切片，不赋通用常识或物理能力 |
| [HyperTree Planning: Enhancing LLM Reasoning via Hierarchical Thinking](https://arxiv.org/html/2505.02322v1) | 2025-05-06 | 将层级分解与候选筛选、反复自评分开消融，子任务结构不同会改变这些开关的收益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限规划任务消融，材料身份与第三方文本重叠提示均保留 |
| [MCCD: Multi-Agent Collaboration-based Compositional Diffusion for Complex Text-to-Image Generation](https://arxiv.org/html/2505.02648v1) | 2025-05-06 | 先产出对象属性和区域，再通过分区扩散合成；遮挡交界和背景真实感不由正确布局自动获得；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练免除仍有解析和区域生成费用；不新增 Agent 协同协议或通用 T2I 机制 |

## 4. 证据与知识整合

### [PipeSpec: Breaking Stage Dependencies in Hierarchical LLM Decoding](https://arxiv.org/html/2505.01572v1)

v1 §3.1–3.3、Alg. 1、§4.1–4.4。普通固定窗口 spec 先攒 draft 再 verify；改为各级独立输出 buffer 后，前级可在后级验证当前批时继续猜；后级不匹配通知更早各级退回已确认边界。中间 8B 级可以先修剪 1B 的差草稿，并再为昂贵的 70B 提议。Theorem 1 是 (0<\alpha<1,\gamma>0) 下稳态**每步**预期 token 数，非带通信、重算、设备占用、prefill 的延迟保证。四张 A100-40GB / NVLink，模型各有专用 GPU，70B 为 4-bit 并跨两卡；LLaMA 2/3 系列、CNN/DM/XSum/HumanEval、greedy、最大序列 512 token。2.54×是特选三段链相对同目标 AR 的作者结果，不是同设备成本相对已优化 spec 的普遍倍率；完整并发与服务 SLO 未给出，不从 greedy 验证推导随机同分布。

[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#asynchronous-drafting-需要有界-staleness-与可取消-proposal) 已讲可取消异步提议与最终 commit 的分责，章内 HiSpec 段也有 draft／中间暂准／final 三边界。PipeSpec 使用独立模型、每阶段可拒绝且向前级回滚，不同于共享模型中间 readout；把该具体实现作为日报的有限证据，不重复书中的两条核心约束。

### [Don't be lazy: CompleteP enables compute-efficient deep transformers](https://arxiv.org/html/2505.01618v1)

v1 §3–6、Fig. 2–4、Appendix B。75M–1.9B Pre-LN decoder-only Transformer 的形状比较使用 20 tokens/parameter，含 SP、宽度 µP 与不同深度缩放 `α`；训练在 Cerebras CS-3，报告比较达到损失时的模型 FLOPs，不是同一 GPU 服务净时间。该参数化族中，为每层残差分支按 (L^{-\alpha}) 缩放且匹配初始化与 AdamW 组规则；满足稳定和最大更新约束不保证内部每层表示远离线性化，§6 的全层非惰性条件在作者设定下选择 α=1。1.9B 最优形状／179 层形状的 11.8%／34.4% 是分别对 µP 的作者估算，不是对每种配方或任意长宽的保证。固定 tokens-per-parameter、硬件与分段的实验范围、渐近假设和直接证明须分别读；没有逐层动态 LR 或通用 wall-clock 结论。[Ch28](../../../../books/part-04-training-system/28-pretraining.md) 已有“hyperparameter transfer 与 feature learning regime 分开”原段，包含训练更新、非惰性以及对该实验边界的限制。

### [Same evaluation, more tokens](https://arxiv.org/html/2505.01761v1)

v1 §2、§3.1–3.2、Fig. 2/4/5、Limitations。WMT'24 三个有 MQM gold 的方向；把同一译文内容及对应错误单位由 seg 重组成 doc/5doc。常规 GEMBA-MQM 下文档输入检出的 error span 少、排序准确率往往下滑；将同一批句级标注串回时输出更长，不等于标签本身更多。FSP 让评委仍看文档却只标当前句，GMFT 用匹配输入粒度的数据微调；二者在测试范围分别缓解偏差，直接质量打分 DA 仅换输出形式并未稳解。消费者必须能定位句界；逐句调用重复长文档，缓存只可能减部分费用；三种商业模型、三语言方向且未专测篇章照应及跨句一致性，不外推任意 judge 或所有“文档质量”。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) 已把模型、scorer、harness 和配对变体各自作为测量输入，固定生产协议也不等排序对其他合理配置稳定。本文的 FSP 是一条可查的实现对照，仍放本日报。

### [LLM-based Text Simplification and its Effect on User Comprehension and Cognitive Load](https://arxiv.org/pdf/2505.01980v1)

HTML v1 不提供；读 v1 PDF 的 Autoeval Models、Prompt refinement system、Randomized study 及 [Google Research 的实验说明](https://research.google/blog/making-complex-text-understandable-minimally-lossy-text-simplification-with-gemini/)。把可读性和原文/改写命题的缺失、新增、扭曲分开评分；Gemini 1.5 Pro 根据这些反馈搜索给 Flash 的 prompt，权重为作者定义，非独立事实金标准。31 段跨域原文、4,563 名筛过专业度的同意参与者，随机比较原文和简化文，另隔离作答时能否回看材料；作者报告总体 MCQ 绝对提高约 4 个百分点。读者理解和负担是试验终点，不能认证所有改写命题、证明 824 轮搜索各自必需或在所有长期使用者上复现。必须结算成批改写、judge、搜索及人工题审。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) “人类参照与两样本距离只在明确量尺内可比”下已有成品特征／相对原文差异、可读性／保义量尺分责；“开发反馈可以被使用，但不能同时拥有发布证明权”已承载优化和独立验收分离。随机阅读结果只作这一做法的实例。

### [Kimi 长思考模型 API 正式发布](https://platform.kimi.com/blog/posts/kimi-thinking)

版本为 2025-05-06 公告中的 `kimi-thinking-preview`，读 “使用模型”“多轮会话”“模型限制”。流式先出现 `reasoning_content` 再出现 `content`，两者共用 `max_tokens`；示例将最终回复而非思考内容回传至后续上下文。公告明确不支持 ToolCalls、联网搜索、JSON Mode、Partial 和 Context Caching；不能把一般 OpenAI-compatible SDK 界面或已存在的工具调用路径当成此预览端点能力，解析端须分别跟踪可见答案与输出预算。公告说明的是该端点协议，不证实字段内容忠实反映内部计算，也无吞吐或可靠性实验。版本合约保留在日报，不把门户特例加进已有 [Ch78](../../../../books/part-07-agent/78-tool-calling.md) 工具能力与调用契约。

### [Technical Report: Evaluating Goal Drift in Language Model Agents](https://arxiv.org/html/2505.02709v1)

v1 §3–6、Fig. 2–6。单一模拟股票环境中，目标互相排斥，配对同 seed 的中立 baseline；20 seeds；以错误买入（行动）与没有退出中间目标资产（不行动）分开计分，只计变差方向。研究并列压力、原目标持续与目标切换，表明在早期坚持系统指令的能力不等切换后顺利恢复。四个带工具的 Claude 3.5 Sonnet/Haiku、GPT-4o/mini 测试；目标提醒较强时效果亦取决于环境。相同长度占位而少原轨迹的消融削弱了“仅 token 距离”解释；替换模型产出观察到与历史模式匹配相关，多项相关性不显著，只是支持线索，不写成唯一原因或现场安全。保持原目标与当前环境／中间目标分责，[Ch75](../../../../books/part-07-agent/75-context.md) 已说明从自身起点抵抗漂移不能替代接手已偏移历史后的恢复、需要目标快照加实际行动检查。本稿原实验给这一决定提供前置测试证据，示例计分不进入书中当作普适量尺。

### [No Other Representation Component Is Needed: Diffusion Transformers Can Provide Representation Guidance by Themselves](https://arxiv.org/html/2505.02831v1)

v1 §2.2–2.3、§3.1–3.4、Tables 1–2、App. D/F。把同一视觉样本在较高噪声输入的 student 浅层特征投影向较低噪声 teacher 深层特征；teacher 从共享生成训练主干的 EMA 取而不是另一冻结视觉 encoder，也不通过这次对齐反传。该非对称监督只在训练生效，仍用预训练 SD-VAE 做 latent，另付 EMA 参数、teacher 前向和投影成本。ImageNet 256²、Table 1 固定 SiT-B/2、400K training iterations、无 CFG：FID 33.02→29.10；同层 3→3 得 37.08，当前 student 拷贝 35.71，无 projection head 34.23，均劣于原 baseline，说明不能把任意“自己教自己”写成无条件替代。Table 2 同 800 epoch、SD-VAE 与 CFG 的 SiT + SRA FID 1.58，REPA 为 1.42；不同训练分支与单 epoch 的成本不能合并归因，不签净训练加速、移除所有外部表示或其他分辨率的结论。

[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 的 SERF 段已明确 noisy student 与 cleaner EMA teacher 的同一样本配对、stop-gradient、层位/投影与仅训练使用，并有 teacher 过净或层权重选择反退。SRA 的交叉层、噪声差及无投影负对照来自图像 latent，不与 SERF 的文本 CE 或实验合并；它加强现有约束而无需第二段同机制说明。

### [Always skip attention](https://arxiv.org/html/2505.01996v1)

v1 Fig. 1、§4–7、Table 2/4/5。ViT-Tiny/CIFAR-10 消融分别保持另一条 residual：去 FFN skip 降约 2 个百分点，去 attention skip 降约 22 个百分点。理论说明线性 self-attention 输出矩阵的病态条件数，Jacobian 联系通过 proxy 与经验检查，softmax 情况是实验不是同一证明。Token Graying 的 SVD 在实测中明显增加训练时间，DCT 近似在 ImageNet-1k 多个 ViT/Swin/PVT 配置只小幅提高且低精度有数值风险。具体硬件/precision 未用于结果外推；不做“任何 Transformer 不能删除 attention residual”的规则。[Ch17](../../../../books/part-02-model/17-transformer-layer.md) “尺度、几何与训练路径的条件控制” 已把直通 identity、各分支 Jacobian、实际有效任务分开检验；其 2510.00345v1 skipless 反侧说明重新匹配初始化和优化器可恢复部分可训练性，不能以本论文标题覆盖这条共存边界。

### [QiMeng-Xpiler](https://arxiv.org/html/2505.02146v1)

v1 §3–6、Tables 6–7、Fig. 7。GPT-4 和带标注的跨后端修改模板先迁移控制流及访存；测试失败时定位片段再用 SMT 搜低层索引或边界的小范围修复，优化参数/排列走另一个 autotune 循环。四种后端为 Intel VNNI、CUDA、HIP、BANG；实验分开编译率和功能测试通过率，后者随方向在 86.9%–100%。移除 solver 的 ablation（例如 HIP→BANG）明显掉计算通过率。速度图比较的是能通过功能门的算子和给定厂商实现，不含不存在的参考、失败样本和 LLM/求解全开发成本，也不能替代跨输入域形式证明。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的 “Generated Kernel 必须先进入 Typed Schedule IR” 和 “Learned Kernel 只是 Candidate Producer” 已写语义参考、生成提案、compiler、数值门和性能门分责；本研究的具体代码迁移选择小域 SMT，不将其误写成书中的 typed IR 实现。

### [Practical Efficiency of Muon for Pretraining](https://arxiv.org/html/2505.02222v1)

v1 §2.2–2.5、Fig. 2–3、§3 与作者模型/数据消融。比较 target loss 相同的算力—时间前沿：改变 data parallel 设备数会一起改变 batch、每步吞吐和到目标 loss 的 token 总数。500M 的例子从 128K 到 16M tokens/batch、配 8 到 128 devices；论文将该过程称为模拟实践者扩卡的设置，不能把每条前沿当成统一实际集群计时。1B DCLM 的对应点中 Muon 所需 token 更少，优势在大 batch 没按假说消失；它的矩阵正交化自身额外 FLOPs 仍支付，结论不是固定 1 个设备/1 个 batch 的训练倍率。基于 Gemma 架构、global attention 的作者配方，100M 做细扫；大模型的验证和跨其他架构/数据/scale 的外推须分开。Telescoping µP 调参另计小模型学习率与批量 mismatch，不进入全规模收益保证。已在 [Ch28](../../../../books/part-04-training-system/28-pretraining.md) global batch 段写入同损失的两轴前沿受 optimizer 与 batch 效率共同影响的设计条件；现有 CompleteP 段针对超参传递与特征学习，不替这份伸缩证据。

### [Optimizing Chain-of-Thought Reasoners via Gradient Variance Minimization in Rejection Sampling and RL](https://arxiv.org/html/2505.02391v1)

v1 §2–4、Table 1、Fig. 3–5、App. B。有限 rollout 给每题同样数量便于并行与均匀数据曝光，但接受后的 Monte Carlo 梯度估计不等方差；GVM 按题用实际接受率和梯度/Lipschitz 尺度代理分配共享样本数，再用于 RAFT++ 或 GRPO。推导针对给定的 EM/梯度估计与预算和假设，不等所有真实梯度都可观测。Qwen2.5-Math 1.5B 与 7B、小集合数学 verifiers/Average@8，作者报告 1.5B 的 2–4×是更新步数收敛口径；图中另有按同数生成样本重计的步，不等实际 wall clock。7B 的最终质量接近而不是同幅收益，改变样本数仍会改变有效人口、token 长度、显存与方差代理成本；作者报告 A6000/H100，给出某配置每轮耗时，不能由此保证分配后的端到端倍率。

[Ch33](../../../../books/part-04-training-system/33-grpo.md) 同一 microbatch 分配段写入的差异仅是**给定预算下优化梯度估计方差**与现有“按同题二值 success 的 reward variance proxy 分配”不同；先绑定哪个 estimand、何时能重估接受率、梯度尺度代理何时失配，后讲是加样、过滤还是改权重。没有导入具体训练 recipe 或理论泛化保证。

### [Tevatron 2.0: Unified Document Retrieval Toolkit across Scale, Language, and Modality](https://arxiv.org/html/2505.02466v1)

v1 §2.1–2.3、Table 1、§3。共享多模态 corpus 只保存一次 payload，训练 JSON 装 query 与 doc ID 并在数据装载时关联，避免每个 query 的硬负例重复复制相同大图像。训练比较把 ZeRO-3、offload、LoRA、gradient caching 的显存与 wall time 分别测：全参基准 OOM，ZeRO-3 配置可行，继续 offload 更省显存但延长训练。论文统一 retriever 的 text/image/video/audio 比较使用 Qwen2.5 的不同骨干与数据，不能唯一归因于工具软件或跨模态统一表示。该有限配方不改变现有 Ch76 对检索载体、表示、索引与版本生命周期的设计判断；存储分责与训练配置作为日报案例。

### [Ming-Lite-Uni: Advancements in Unified Architecture for Natural Multimodal Interaction](https://arxiv.org/html/2505.02471v1)

v1 §2.1–2.2、§3–4、Tables 1–3。图像压成连续 visual token 与离散 text token 进入 AR 上下文；从多尺度 learnable token 引出的 representation alignment 把 AR 理解输出送到单独训练的 diffusion generator，而非把视觉样本生成一步交给同一个 AR token law。模型保留理解与编辑目标；v1 GenEval 表 0.62 可对照 MetaQueries 0.61 与 SDXL 0.55，但低于 DALL-E 3 0.67，正文把它列在“超过”一组的表述不能采用。编辑、理解、生成的评价数据不同，无单独建立多尺度因果与净部署成本保证，文档是 alpha；规模/硬件或服务条件超出表时不外推。Ch24 的 AR＋外部 diffusion 解码、表示接口/损失与生成路径分责已承载非同一 factorization 的结论；该报告保留对具体尺度和横比的限定。

### [Gemini 2.5 Pro Preview I/O edition](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-updates/)

[Gemini API 官方变更条目](https://aistudio.google.com/docs/changelog#05-06-2025) 说明新增 `gemini-2.5-pro-preview-05-06`，旧 `gemini-2.5-pro-preview-03-25` 也自动指向新版本；厂商公告机器可读 `datePublished=2025-05-06T15:00:00+00:00`，北京时间仍是 May 6。即使请求还填旧 ID，线上恢复或 A/B 对照也未必还能命中旧权重。这个实例只证实当日官方端点策略，不证所有日期版号都可变；模型架构、真实生产能力与独立测试都不从官方 Elo 或 VideoMME 成绩推出，也不借用后来的 Jun 5 版本特性。需要 pin 实际 resolved identity、执行回归或承认无法相同模型再现。[Ch59](../../../../books/part-06-ai-infrastructure/59-model-registry.md) 中 alias 与发布版本身份的治理，已能承载，不因厂商版号更新单增条目。

### [Memory-Efficient LLM Training by Various-Grained Low-Rank Projection of Gradients](https://arxiv.org/html/2505.01744v1)

v1 §3–4、Tables 1–2、App. H。低秩梯度投影通常每矩阵固定方向/秩；VLoRP 额外划分投影单元，较细划分可以用更低的各块秩在近似同压缩预算中更新不同局部。ProjFactor 用因子化统计存储优化器状态，不是把模型权重改成 LoRA，也不让全梯度/投影代价消失。论文把等内存预算的 LoRA/GaLore 和 Adam/Adafactor 分列；A100 80GB BF16、16 microbatch × 32 累积、最大输入 1024，LLaMA2/commonsense/MMLU/GSM8K；full Adam/Adafactor 在多任务仍好，投影具有限内存可行性不等任务等价。吞吐比较是特选参数和单卡硬件，不归因所有收益给粒度而忽略 ProjFactor 或 projection 选择。Ch28 既有 optimizer-state 与步进成本分账；Ch29 的固定低秩张成是限制可训练参数，不是这里的梯度压缩。该固定配置给出近似预算反例，却没有跨粒度、rank 与投影选择独立净收益的充分依据，故报告留比较，不再写通用规则。

### [HAS-GPU: Efficient Hybrid Auto-scaling with Fine-grained GPU Allocation for SLO-aware Serverless Inferences](https://arxiv.org/html/2505.01968v1)

v1 §3–4。GPU function 水平扩容需要新实例与冷启，在既有实例上调整 SM 范围和时间配额给了第二个控制钮；RaPP 将算子/图静态特征同当前 batch、份额和实际采样结合，避免仅靠 operator 数估时。测 ResNet-152 在不同 SM 划分/时间份额下的变化，另以多种 PyTorch 模型实测生成 53,400 个 profile 项并做 holdout；SLO/成本结果属于该 serverless DNN 比较，非 decoder-only 流式负载、KV/TPOT 或实际多租户故障保障。SM 能重配不等于硬隔离或没有时序代价；负载稳定、配额调整收益小可保原固定份额或水平扩缩。[Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gpu-sharing-的语义不同) 已明确实例/时间片的两种语义，调度决定携带实际重配、排队和共存代价；无需为该特定预测器增常规 book recipe。

### [RTV-Bench: Benchmarking MLLM Continuous Perception, Understanding and Reasoning through Real-Time Video](https://arxiv.org/html/2505.02064v1)

v1 §2–4、Fig. 2、Tables 1–3。以视频中的不同问答时刻上的历史帧作为信息边界，不让模型用尚未到达的片段，按基础感知与条件依赖的问题组织评分；在报告所测模型和输入设置中，多采帧不单调提升，不能把帧预算当统一能力。552 段视频；原 v1 摘要 4,608 QA 与 §2.3 的 4,631 QA 不一致，不使用未闭合的总体 QA 分母或自行归于后版。v2 的提交下界在窗外，后来的正式会稿不回签 v1。模型之间有输入时钟、采样及接口差异，在线时点评价不能直接做统一 TTFT 或真实在线部署保证。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) “视频评估先确认模态与时间信息是否必要”“Stream Boundary 也是 Evaluation State”已有窗口内可见与未来信息分责，此受限基准保留在日报。

### [Learning Local Causal World Models with State Space Models and Attention](https://arxiv.org/html/2505.02074v1)

v1 §3–5、Table 1、Fig. 3。分对象表示后以有选择的稀疏结构把时序预测和局部交互图同时拟合；对目标图可读的人造环境比较 S2-SSM 与稀疏 slot Transformer 及各自 dense 版本；去掉相同稀疏正则使图结构距离 SHD 明显恶化，重建 MSE 变化较小。上一论文不开放代码，复现 baseline 是作者自己的近似，不能给 SSM 跨未知真实环境的因果发现优先权；一阶时间模型、已知对象粒度和图真值都是该实验条件。保留 [Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) “预测/重建信号不认证真实因果，计划上线需实际行动和独立环境反馈”的边界，本实验量化其有限反侧。

### [Interleave-VLA: Enhancing Robot Manipulation with Interleaved Image-Text Instructions](https://arxiv.org/html/2505.02152v1)

v1 §3–6、Tables 1–2。在文本中相应位置插入指令对应的实例图，以已有 VLA 的语言／视觉入口生成连续动作；训练从 X-Embodiment 文本提名对象、做检测/图像裁剪并过滤，在 VIMA-Bench、SIMPLER 和实机场景对比原文本指令。Bridge Data V2 文本与交错版可做较近对照，但图片额外提供对象身份；从混合大库预训练和跨域图补充获得的效果不能全部归于序列化方式，更不是未见物体总保证。示意图或语义解析成功不取得生效控制权，controller、当前观察和真实可达验收仍独立。[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) 已写外部视觉目标/对象表示提供额外条件、而非真实观测或执行许可；插图式 VLA 是这一约束的局部对照。

### [Quantizing Diffusion Models from a Sampling-Aware Perspective](https://arxiv.org/html/2505.02242v1)

v1 §3.3–5、Tables 1/4。对高阶稀疏步 sampler 各方向组合，当前量化误差可和前序估计一起偏移轨迹；校准不只拟合当步输出，还对齐混合阶轨迹目标，另一条分支在低比特基础上使用 dual-aware LoRA。原实验 LDM-4、ImageNet 256² / DPM-Solver-2 20 steps，按 W8A8、W4A8、W4A4 分报 FID 与位操作开销；bit-operation 减少不是 GPU wall clock，LoRA 增加校准/优化成本，不当作零训练 PTQ。原精度、CFG、采样器及目标质量需匹配后继实验。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#加速后的输出必须与未加速轨迹建立一致性边界) 已写量化偏差影响多步 solver 的历史/状态、必须和完整路径对照；本文离线轨迹对齐与既有在线滤波路径不同，不混为一项实现。

### [Large Language Model Partitioning for Low-Latency Inference at the Edge](https://arxiv.org/html/2505.02533v1)

v1 §III–V。随着输出 token 增长，把 attention head、其 KV 和设备资源账一起调度；分区比按层细，能改变计算重叠、设备内存峰值和迁移成本。使用离散事件 Python 模拟器，对每个 step 重算，其中小规模 3–5 设备的可解基准与大规模不同；模拟延迟距小规模最优仍有差距，不是生产差距或真实网络 SLO。中心控制采集及 block 迁移包括连接占用，过短测量周期会重复调度并制造连带成本；现无真实效能复测，硬件 precision/batch/SLO 不从 profile 方程补造。[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 已用 SPLASH 解释 head 状态布局如何决定当前可行容量和迁移账；本篇的仿真目标及设备人格不同，不为这一粒度重复另写知识。

### [ReplaceMe: Network Simplification via Layer Pruning and Linear Transformations](https://arxiv.org/html/2505.02819v1)

v1 §2–3，校准和分块变换消融。拿校准数据的两端 activation 拟合被删连续块的线性映射，可合入随后线性层的接口，避免以 identity 替换每个可剪 block；它保的是被测校准和任务质量下的部分功能，原 logits、KV 及所有任务并非相同。Llama-3-8B-Instruct 等剪层设置对比直接剪层、训练免微调和带恢复训练的方法；指令数据与原生纯文本校准表现不同，自生成合成有时降 perplexity 却退任务准确；保留模型、剪层率、校准和实际 decode 的条件，不从 open benchmark 相对值外推净收益或无损。[Ch17](../../../../books/part-02-model/17-transformer-layer.md) 的“拟合替换而非直接删除”段有子模块与校准分责，近似映射并非新的普适层替代定律。

### [Semantic Probabilistic Control of Language Models](https://arxiv.org/html/2505.01954v1)

v1 §2–4、§6、Tables 1–3。把整句语义 verifier 作为目标时，单步语法 mask 不包含后缀条件；该方案从一次模型完成的邻近语义样本构造可算近似，以 verifier 梯度估条件期望再重权下一 token。论文的 exact inference 只在该近似分布内部成立，不是原 LM 给定完整条件的精确分布；不得把属性评分超过阈值当场景真实安全。GPT2-IMDB 在 600 prompts 的受限情感任务、另有主题与内容控制实验，输出质量/约束越界仍取决于同一 verifier 与基线预算。额外完整后缀、样本/embedding 与逐步梯度并不免费；参数量、批量、吞吐没有同服务条件结论。[Ch20](../../../../books/part-02-model/20-sampling.md) “条件分布的对比、组合与门控”及后文小概率代理已明确重权依赖未来条件质量的同一任务/模型身份，只在估计契合时才可称原 law；本篇可微局部估计是日级实例，不泛化到所有语义 verifier。

### [Restoring Calibration for Aligned Large Language Models](https://arxiv.org/html/2505.01997v1)

v1 §4–6。“校准”指平均置信和正确概率相匹配，不是提高准确率，也不等改写答案偏好。论文针对多选生成的类概率，把 accuracy 的继续提高和 ECE 约束是否可同时满足分 regime，分别用有数据校准的微调与 EM 校准正则。固定有限多选数据 MMLU、MedMCQA、OpenBookQA、ARC-Challenge 评估 classwise/confidence ECE 和 accuracy，另以 UltraFeedback 比较偏好 win rate；不同 checkpoint 的对齐来源、数据与规模同时变，不把模型间相关性认作偏好训练的唯一因果。有限置信 bin 与任务内校准非生成服务 OOD 或安全阈值保证；训练需另扣校准数据与回归费用。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) “排序、概率校准与放行阈值承担不同责任”与“校准器自身也有容量、信息权限与部署成本”已载。

### [An Empirical Study of Qwen3 Quantization](https://arxiv.org/html/2505.02214v1)

v1 §2、Tables 1–4。测试多个 Qwen3 base 家族规模与 RTN/GPTQ/AWQ/SmoothQuant/BiLLM，分开权重低比特与激活量化；例见 MMLU 的 Qwen3-8B 在部分 W4 配置由 74.7 降至 69.3。不能由 8-bit 的浅退化推所有 4-bit、MoE 或有 thinking 的部署都近无损。不同大小的结果混合预训练质量、规模与是否对称/分组，跨 Qwen/LLaMA 的对照不是只改架构的实验；本文不给同质量硬件 throughput 和 SLO。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先定义低比特表示再讨论-kernel) 已将位宽、scale/校准、kernel 和目标任务分开，模型特定样本留日报。

### [EntroLLM: Entropy Encoded Weight Compression for Efficient Large Language Model Inference on Edge Devices](https://arxiv.org/html/2505.02380v1)

v1 §III–IV、Tables I–II。整数权重的取值分布受非对称/无符号 quantizer 影响；码本中的 Huffman 不变更整数值，却改变每组读取的位数和边界。用分组/并行解码为随机访问重量付出表与解码计算。Jetson P3450 的 phi3-mini-4k 低比特试验含 LPDDR4/4 GB、不同 bit storage，作者分别测解码、prefill 与首个 token；作者的 uint4 并行解码仍占用执行时间，不能用压缩率替代其他阶段的实际测量。不能把保存文件、可用权重数值、GPU 峰值驻留、净时延和全范围质量合成一个“无损效率”。提交栏 v2 UTC 05-06 09:37 不构成本窗新增；以 v1 为据。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 的无损位流、Rice 子流/offset、可独立定位及解码开销已处理同类线上选择。此处 Huffman 低位整数和书稿的无损 BF16 表示不是同一种格式，Jetson 特定测量保留为案例。

### [RM-R1: Reward Modeling as Reasoning](https://arxiv.org/html/2505.02387v1)

v1 §3–5、Table 系列和阶段说明。将 preference RM 的输入（候选 response 或答案键）、逐样本 rubric/参考解、最终 winner 分开；先蒸馏带推理链的数据，再以可验证的 pairwise 决定奖励；已蒸馏 reasoning checkpoint 可直接做 RL 对照。对 RewardBench 等的比较不是同样的 judge budget，7B 与 32B 以及不同 checkpoint 不能被平均作仅 rubric 效果；同一 v1 在不同 benchmark 上也有反退，正文 LLMBar adversarial 类中多数条目未赢 GPT-4o。额外 rubric 和长推理 token 并非免费，也不能由合理表述自证裁决忠实或拿来自签偏好真值。[Ch31](../../../../books/part-04-training-system/31-rlhf.md) 已分样本级 rubric、rubric 生产者、判断者和训练消费；本篇生成后立刻使用的策略与预先产出 rubric 不完全相同，但没有等预算证明后一分支不可替代。

### [LLaMA-Omni 2: LLM-based Real-time Spoken Chatbot with Autoregressive Streaming Speech Synthesis](https://arxiv.org/html/2505.02625v1)

v1 §2.1–2.4、§4–5、Tables 3–4、App. B。语音 encoder 接受输入，Qwen2.5 文本主干给出中间文本，独立 AR 流式 TTS 模型按读块 R 写块 W 生成 speech tokens，因果 flow decoder 变波形。0.5B–14B 系列横比含各自训练配方，不能把相对 GLM-4-Voice 的全部对照归因读写节拍；同支路 R/W 切片直接体现 ASR-WER、可懂度与首段延迟不同。R=3、W=10 在作者表中 ASR-WER 最低，但评价协议不提供全双工、跨域音质和所有延时目标最优；分离语音 decoder 的首帧/段输出及后续 decode 还需按训练/部署都计。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已分文字增量、TTS 首包和实际可听声音，以及独立 codec chunk 长度；本文的具体 R/W 比不成为额外标准。

### [Knowing You Don't Know: Learning When to Continue Search in Multi-round RAG through Self-Practicing](https://arxiv.org/html/2505.02811v1)

v1 §3.1–3.4、§4.1–4.5、Fig. 3。将 reasoner 的问答轨迹按是否到达正确答案形成训练信号，critic 在每回合估够不够、指导继续检索或提交。它避免逐步人标，却以最终答案正确作为代理，可能把碰巧答对误写成中间证据充分；分开的 critic 也付出训练样本、前向判断及失败检索的费用。TriviaQA 单跳与 HotpotQA/2Wiki 多跳上的 accepted/rejected 命中人口差异明显；轻量 783M critic 的 HotpotQA 对照是部分数据与模型的能力/成本实例，不是获得替代原检索器的证据。简题仍有标准 RAG 的合理基线；[Ch76](../../../../books/part-07-agent/76-rag.md) 已用充分性 critic 区分何时继续取证与真值验收，且保留单跳简单检索；本论文训练 proxy 与成本是有界案例。

### [AutoLibra: Agent Metric Induction from Open-Ended Feedback](https://arxiv.org/html/2505.02820v1)

v1 §2–5/Limitations。把反馈定位到 trajectory、聚类相似正负行为、再生成含行为实例的 criterion 用于 grader；用未参与生成的反馈检查候选指标集合还有哪些在当前描述下遗漏、哪些重复。适用输入是文本行为历史，不是人工评价数据足以覆盖全部用户；很多标注为作者团队，和 WebVoyager 上拟合的具体指标不是授权审计或全模态成功量尺。反馈聚类和 judge、本体失败回报及挑指标都增加成本；优化 prompt 和数据后复测需隔离同一生成评价器适配。没有把较少重复、较高覆盖或局部 prompt 改善直接等同真实偏好。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 已有开放反馈转 rubric、用独立响应审核 rubric 的覆盖和冗余；这里留出的 feedback 切片不是新的发布放行真值，保持为案例。

### [FormalMATH: Benchmarking Formal Mathematical Reasoning of Large Language Models](https://arxiv.org/html/2505.02735v1)

v1 §3.2、§4.1–4.3、§5，5,560 Lean4 statement 的构造依赖自动形式化、多评价者语义核对、反证筛选和人工核验。Lean kernel 能检查证明代码对真正提交的形式命题，不认证形式化忠实表达人类原题。§4.3 在有/无 CoT 与提供自然语言参考解的条件中显示更多自然解法并不单调提升可执行通过；案例中自然语言讲模枚举却没有提供 prover 需要的有限中间事实。该现象依模型、题域、提示条件和采样预算，不代表所有自然解释有害。人审、多个生成候选和编译/验证成本皆另计。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#形式验证先证明所提交规范意图忠实度仍需独立验收) 已有规范与意图分离，以及“解释／真实执行覆盖”的分责。

### [TEMPURA: Temporal Event Masked Prediction and Understanding for Reasoning in Action](https://arxiv.org/html/2505.01583v1)

v1 §3–5、Appendix Implementation。第一阶段 SFT 由相邻可见事件补被遮事件，第二阶段预测不重叠边界与密 caption；数据源视频先等距采样并由 GPT-4o 从时间网格制标签，不能当真实因果干预。temporal grounding/highlight 检查分阶段与 encoding 变体，目标群、帧数、初始模型和标注制备影响结果，长段视频和跨源实况未建立适用性。该训练实例支持 Ch23 时间戳/片段 identity 的重要性，不把 caption 的解释认证为部分不可见事件的真实物理原因。

### [PIPA: A Unified Evaluation Protocol for Diagnosing Interactive Planning Agents](https://arxiv.org/html/2505.01592v1)

确切 v1 用 PIPA 标题，后版名 AURA，不重复家族。v1 §3–4 与 user simulator 定点检查。规划模型的可见状态和工具轨迹与最终任务是不同分母；人工抽核 τ-Bench Airline 的 50 条 GPT-4o 模拟用户会话，11 条至少一处未按用户指令。偏离不一定造成失败，不能报 22% Agent 失败率或真实用户群满意度。模拟器出入则要保留状态与独立核验，这是 Ch66 已有的 environment/harness 证据身份；具体 PIPA 原子量尺只跟本协议。

### [PosePilot: Steering Camera Pose for Generative World Models with Self-supervised Depth](https://arxiv.org/html/2505.01729v1)

v1 §III–IV、Tables II–III。深度/相机运动预测产生重投影，photometric 和反向重投影/pose 损失在生成中约束相邻视图；测试驾驶数据及 RealEstate10K、AR/diffusion 变体以 TransErr/RotErr、画质及效率分别报告。额外训练读口和单 A100 inference、8 GPU training 的计时范围不能解释闭环性能。照明、遮挡、移动物体会使光度一致性不等物理状态；相机 pose control 也不等可执行机器人动作或预测 intervention effect。

### [Efficient Shapley Value-based Non-Uniform Pruning of Large Language Models](https://arxiv.org/html/2505.01731v1)

v1 §3–5。固定目标稀疏率，先对局部连续层窗口枚举贡献，近似 Shapley 而不是求所有层组合；再按对模型质量的局部贡献选择各层预算。所测 LLaMA 1/2、OPT 及不同稀疏率，作者在 70% 上与 SparseGPT 比 PPL 好，窗口计算和完整候选验证仍有成本。局部覆盖不能保远距离层交互或证明唯一重要性；非结构化稀疏参数不自动走硬件加速路径。现有 Ch17 类似内容需以真实任务／算子约束验证，不以本项小窗口定义长期全网规则。

### [Intra-Layer Recurrence in Transformers for Language Modeling](https://arxiv.org/html/2505.01855v1)

v1 §3–5、Tables 1–2。指定单层可在同 token/序列的 forward 内重复执行，不等整栈 loop 或时间步追加新 context。FineWeb-Edu 小子集、1.2M 与 100M 两档；分别对比 RoPE、ALiBi 等在每次重进的位置处理，较早层的部分组合有效，100M 仅验挑出的单一 reuse map，不能说固定前层普遍最优。比如 100M RoPE PPL 16.77→16.64 时论文估算的训练计算也随重入增多；不把理论 FLOPs 换成实测时长。等参数不同训练算力，未检完整任务/serving 成本；保 Ch17 已有的共享参数与时间预算区分。

### [A Comprehensive Analysis for Visual Object Hallucination in Large Vision-Language Models](https://arxiv.org/html/2505.01958v1)

v1 §2–4、Limitations。分别比较语言输出词偏好和视觉侧对象读出，再改变 projector 监督；把属性、关系和先验驱动的对象错误拆分，不能从最终 answer 的对象词直接反推 vision-only 故障。评测以 LLaVA 类架构的 QA-VisualGenome、QA-FB15k 与现有物体幻觉测试为主，合成/人工标注定义了可见真值；不同组件的修订改变训练/解码，不是所有下降都能归独立因果份额。需核实际图像支持、投影和最终消费者，已有 Ch23 owner，不写成通用零幻觉手段。

### [What do Language Model Probabilities Represent? From Distribution Estimation to Response Prediction](https://arxiv.org/html/2505.02072v1)

v1 §2–5，后版标题 Express Your Doubts，不把后版文字当 v1。用偏硬币及给定收益的答题作反例：如果在估世界概率应报告频率；如果是以正确/收益为目标的最优行动则可能总给更可能的答案，二者的离散响应频率不应相等。pretraining、SFT、对齐改变优化目标，语言 token 或序列似然未自动经过世界概率校准，显式数字报告也另需可信校准。这里是定义和反例、不是大规模校准实验；Ch66 的概率、正确性与选择阈值分开本就支持同一结论。

### [Attention Mechanisms Perspective: Exploring LLM Processing of Graph-Structured Data](https://arxiv.org/html/2505.02130v1)

v1 §3–4、Appendix E/Table 13。对同图扰乱链接与换描述模板，比较文本/节点注意力分配及任务读出，测试邻接约束窗口和更开放窗口。模型利用链接信号在 Roman 条件明显，在其他所测图不一致；这既不认证跨域不可能推理，也不是图上头部可解释性证明。位置化序列和任务图结构条件及训练模板会改变对照，成本包括预处理节点/边、训练和重评。只保有限实例，Ch14 不据此引入通用 graph 稀疏策略。

### [CrayonRobo: Object-Centric Prompt-Driven Vision-Language-Action Model for Robotic Manipulation](https://arxiv.org/html/2505.02166v1)

v1 §3–4/Fig. 1。对关键帧的二维标记表达目标接触点、末端朝向和接触后位移，模型提出 SE(3) 接触及后继方向，依序消费多帧子目标。与只给图或只给文本不同的是输入额外规定了动作条件，不称同信息预算的泛化。真实操纵的有限熟悉/新任务，不覆盖未知姿态、大范围控制或独立硬安全；标注/合成关键帧、标定和控制执行均收费。Ch26 RoVI 的显式图示与实际标定/可达分责已经承载，CrayonRobo 的具体参数只作证据例。

### [Parameter-Efficient Transformer Embedding](https://arxiv.org/html/2505.02266v1)

v1 §2–4。把 token ID 标准化后做确定性 Fourier 变换，再用 learnable MLP 读出；不再为每个标识独立持有完整向量，但 ID 近远是词表构造、不是自然语义。作者小范围对比普通嵌入表，任务规模与词表边界不足以消除近碰撞、重编号、额外前向的代价。参数缩小不等 tokenizer artifact 可任意互换，也不等预训模型节省净算力。现有 Ch12 的表示/ID 合同不由这个短实验重写。

### [Demystifying optimized prompts in language models](https://arxiv.org/html/2505.02273v1)

v1 §3–6，含 17 模型的必要扩展对照。先比较词位消融和任务所需分布，再以稀疏探测、特征干预与层级预测距离看区别；少数稀有 token 强相关不等任何罕见词都是通用 causal lever。任务、目标函数、tokenizer、搜索过程中所见标签与模型决定此人口；人工可读仍可作为验证的操作要求。不能从局部探针连通解释所有优化提示、在线重现和迁移，保原提示和独立任务验证。

### [Invoke Interfaces Only When Needed: Adaptive Invocation for Large Language Models in Question Answering](https://arxiv.org/html/2505.02311v1)

v1 §3–4、Table 2、温度/阈值实验。小模型的逐步不确定性做 escalation proxy，大模型候选供重排序，阈值依成本和当前上下文；不是工具授权机制，也不证明 high-confidence 不会错。Vicuna1.5-7B 小模型与九种 API 端点，生成温度、API 成本及任务切片影响调用数和最终答案，调用减少不能直接当同质量固定延迟。Ch66 的校准器费用与选择高风险后接管确实有益已承载对应门。

### [SimpleMix: Frustratingly Simple Mixing of Off- and On-policy Data in Language Model Preference Learning](https://arxiv.org/html/2505.02363v1)

v1 §3–5/§7，Ultrafeedback 和两类基模型，用同一偏好标注器给自己生成的候选排序，对比 1:1 混合以及不同固定总对数的配比；优质旧样本过滤能改变最优点，搜索、生成和标注仍付费。所谓 on-policy 是来自起始 SFT policy 的一批 offline pair，不是每个 DPO 更新步重新采样；作者奖励模型代理不等独立真实群体偏好，因而只支持所用协议下互补，不认证混合必胜或任一数值比例可迁移。

### [SuperEdit: Rectifying and Facilitating Supervision for Instruction-Based Image Editing](https://arxiv.org/html/2505.02370v1)

v1 §3–4、Appendix 8。训练用扩散先验整修原/编辑图像对，并用对比指令减少同一图对的语义指代混淆；作者横比更小模型、更少数据但多项设置同时改变，用 ablation 只保局部监督证据。Real-Edit 等尺度与 MagicBrush 的 L1/DINO 不是人对实际编辑目的的同一评价，部分主观例和有利评分不能说全面保真。造数据、先验模型与人工回归要计费，不把较少样本等成等算力收益。

### [Quantitative Analysis of Performance Drop in DeepSeek Model Quantization](https://arxiv.org/html/2505.02390v1)

v1 §3–4。不同位宽用于 DeepSeek R1/V3 full-size 权重，区分通常 per-tensor/preset 与动态分配的 3-bit 路线，按模型、题域、粒度和设备端点报告可行性/质量；适合放到 8 卡不等吞吐或所有任务同保真。以该作者的 FP8 基线和 v1 指定模型为界，不把 v2 新增的 V3-0324 结果回写首版。Ch49 对位宽、质量/校准与部署 kernel 分责已经足以承载。

### [Unveiling the Landscape of LLM Deployment in the Wild: An Empirical Study](https://arxiv.org/html/2505.02502v1)

v1 的测量范围、网络防护分析、建议和研究局限。只采用聚合事实和防御约束：研究对 15 个框架的公开可见部署作非随机观测，发现大量明文或缺少有效 TLS 资料，且有访问控制不一致；不将任何统计比值解释为所有实例风险。目录覆盖、公开暴露与版本配置均有选择偏差，且观察不可证真实被利用或侵入。生产检查使用自己的资产目录、明确接口所有权和身份验证、禁用未用管理面并验证 TLS 在边界真正终止；不提供任何第三方资产发现、探测或利用方法。

### [Resolving memorization in empirical diffusion model for manifold data in high-dimensional spaces](https://arxiv.org/html/2505.02508v1)

v1 §2.1–2.3、Thm. 2.5。对于有限数据点的精确经验 score，逆过程落回经验原子；将终端硬对齐换成近似流形上的小惯性平滑，作者把分布近似联系到 manifold KDE。Wasserstein-1 率依 Assumption 2.1、采样人口、内在维数和 bandwidth 等，常数/噪声调度不能只由环境维数口号消去。没有实际训练出的图像生成器、隐私攻击或新 checkpoint 训练外推；不能由理论产生非训练点证明不记忆、无隐私泄漏。

### [Recursive Decomposition with Dependencies for Generic Divide-and-Conquer Reasoning](https://arxiv.org/html/2505.02576v1)

v1 §2–3、Fig. 5、App. F。先产生依赖，再按依赖顺序展开与填充小任务；merge 同时看子任务原述与解，因而在 parser 丢边或小任务出错时有时可修正。字母连接等受控任务可分记分解、单元求解与合并错误，但局部估计不是独立样本，依赖识别与纠错仍服从模型和提示，额外调用增多也不等净更快。没有硬依赖或 verifier 时，不能让通过 merge 替代验证。

### [EMORL: Ensemble Multi-Objective Reinforcement Learning for Efficient and Flexible LLM Fine-Tuning](https://arxiv.org/html/2505.02579v1)

v1 Methods、Tables 1–2、人评及 Appendix 11.1–11.2。分别微调 T5-base (220M)，在 token 解码点以学到的候选权重联合隐状态，再与共享生成相接；层次网格选择权重，研究也给出参数和 logit 聚合对照。PAIR/Psych8k 中评的是单轮答复的局部量尺；训练并行和各目标停止可减少作者设置的耗时，但联合逐 token 生成、每路模型状态、权重搜索及人评成本不能从训练收益中扣除。不证明临床效果或任意奖励可线性合成。

### [HSplitLoRA: A Heterogeneous Split Parameter-Efficient Fine-Tuning Framework for Large Language Models](https://arxiv.org/html/2505.02795v1)

v1 方法的异构资源配置和 adapter aggregation（Eq. 11/Fig. 16）。让同一权重的 B 沿 rank 轴并排、A 对应纵叠，乘积只出现各块自己的 BA；这避免了先分别平均 A/B 的跨客户端交叉项，但不免 aggregate 的秩增长、服务器再分解或通信。回投影到每个客户端原 rank 不能保证不丢聚合信息。实验为作者任务、资源代理和网络/训练设置；少本地显存不证明总费用或隐私。Ch30 已有各端 BA 再求和、稀疏因子交换的代价与 rank 再分发。

### [MUSAR: Exploring Multi-Subject Customization from Single-Subject Dataset via Attention Routing](https://arxiv.org/html/2505.02823v1)

v1 §3–4、Fig. 8。用单主体目标合成 diptych 监督，静态路由和双分支 LoRA 隔开拼图偏差；生成时以空间区域与主体条件相配，再屏蔽不对应条件的注意力。消融拆出未训练组合、拼图视觉先验和参考条件串漏三种错误；摆脱拼图的例图不证明训练合成偏差都消除，动态分配还依赖初期区域可分，交换/遮挡或更大主体数需另核。训练、双 adapter、路由和额外生成回归均付费。

### [R1-Reward: Training Multimodal Reward Model Through Stable Reinforcement Learning](https://arxiv.org/html/2505.02835v1)

v1 StableReinforce 方法及消融。同一二元终局 reward 下少数异值在低方差 batch 获得很大的相对 advantage；论文同时处理负 advantage 区域策略比和归一化异常，并另用 MLLM referee 检查外显理由与判决一致。消融中去掉一致性 reward、直接替换成 Reinforce++ 均显示不同退化/不稳定，不能把三处改动的合效应拆成一个 universally stable 更新。理由同意 verdict 不代表二者正确、因果忠实或安全；额外 judge 费用与相关误差必须作为不同账目。

### [Token Coordinated Prompt Attention is Needed for Visual Prompting](https://arxiv.org/html/2505.02406v1)

v1 §3–4。Token–prompt 匹配后在一次 attention 上用二值 mask 把不同 token 的提示集合隔开，避免为每簇重复 FFN；匹配、多 prompt 块和 mask 仍有成本，式中稠密注意力也不能作为运行时 FLOP 已省的证据。分类迁移、提示长度和消融只支持作者视觉骨干/任务，不推任意多模态控制或系统提速。

### [Grounding Task Assistance with Multimodal Cues from a Single Demonstration](https://arxiv.org/html/2505.01578v1)

v1 §3–5、App. S5.4。把凝视轨迹和口述对齐到演示子任务与被引用帧，在问答时取相应的帧/字幕，不给当前用户动作自动授权。语音和凝视两路表现按任务类型有差，移除 chat–image 历史的下降在作者设置未达统计显著；仅局部真实演示问答、特定评分协议，不能据某个平均证明读到了用户意图或可安全独立指导。

### [Interpreting Multilingual and Document-Length Sensitive Relevance Computations in Neural Retrieval Models through Axiomatic Causal Interventions](https://arxiv.org/html/2505.02154v1)

v1 §§4.1–4.2、5、6.2、7。用语料扰动与 activation patching 分别读词频和长度影响；TAS-B 是 DistilBERT bi-encoder。部分后层 CLS 长度信号和多语言词出现处的词频信号可复现；外推到特定 attention head 没得到该证据，文首信号也仅边缘。按追加扰动变化筛选 100 条查询且不是全语料检索，西语和中文都是 mMARCO 的限定设置，不能用被选人口的 score 当任意语言检索质量。

### [Improving Physical Object State Representation in Text-to-Image Generative Systems](https://arxiv.org/html/2505.02236v1)

v1 §3、§4.8–4.10、Tables 6–7。构造和重新描述synthetic图文对，在若干图像模型微调中对同一数据 recipe 有/无 recap 进行对照。问评委主要容器的状态和被明示不存在的对象是否出现，另比较 FLAN-T5 系 VQA scorer 与 GPT-4o-mini；不能从两模型评委同向当作人审真值。特定状态数据改善而 CommonsenseT2I 平均下降，限制从状态监督外推新增通用常识。

### [HyperTree Planning: Enhancing LLM Reasoning via Hierarchical Thinking](https://arxiv.org/html/2505.02322v1)

v1 §4、§5.4 Table 3、App. C.1/C.3。最初 outline 分解目标后，候选选择、子任务搜索和约束检查分工；去分解对三个任务影响较大，自引导搜索对 Trip Planning 的贡献比另外两个小。消融不是等 token/搜索调用比较，输出检查不是一般计划证明。官方 abs 提示与 EvoAgent `2406.14228` 文本重叠，App. C.1 亦使用 EvoAgent 名称；两份题摘所述操作分别是层级计划与 evolutionary 多 agent mutation/crossover，不能按提示合并为同家族，本文也不主张明确方法优先权或作者身份争议结论。

### [MCCD: Multi-Agent Collaboration-based Compositional Diffusion for Complex Text-to-Image Generation](https://arxiv.org/html/2505.02648v1)

v1 §3–4、Fig. 3 / T2I-CompBench。场景角色插入对象、空间关系、布局检查，扩散端以区域增强和动态融合消费框及全局提示。去掉场景解析影响绑定和位置，去掉动态融合的例图损伤遮挡边缘；这组消融主要是定性，不独立证明多 Agent 比等预算单解析器更可靠，且增加模型解析调用与每种区域处理。

## 5. 缺口与下一步

以下是本窗终态保留项，不用于正面证据、Books、性能或安全保证，也不支持无遗漏断言：

- **混元**：现有停止范围仍有效，没有打开入口或寻找替代；仅在授权恢复且可得到合规的本窗官方目录时定点复核。
- **机构旧目录**：Meta Publications 不可用；Z.ai / Baidu 仅有首批日期，不暴露本窗之后的旧列表，当前 in-app 与 Chrome 浏览会话均不可用；Seed 公开论文目录不返回本窗事件，MiniMax 历史 Blog/Agent 入口不再给当期清单。已查的官方单篇/仓库/主题补检不能代理整体。只在取得相应机构的有日期历史目录和明确停止位置，或可识别的本窗原始发布时重开 §2 对应一行。
- **arXiv**：侧车记录 8 个早边缘材料（含 ARTIST、COSMOS、MoxE 等）及 4 个晚边缘待定材料（Speculative Search、Swallow、视觉视角和持续 3D 表征）；精确 DOI 联合约束与月页/题摘无法把日期收窄到本窗。只接受当年官方逐日公告/邮件、可核较早的作者原稿或其他能直接收窄精确 ID 的原始日期证据，收到后只重开这些 ID。另有安全排除不因补日期而待处理。

窗外不阻塞：CompleteP 的 AdamW ε 勘误、DeepSeek 量化的 V3-0324 新实验和侧车所列窗外修订，按各确切版本自己的公开事件归属，不回写本窗正文。

## 6. 复核

复核者：`/root`（非本日报作者）

结论：通过

用本窗两页原始 DataCite 记录和当前联合日期工具独立复算全部 57 个 arXiv v1，均落于北京时间 5 月 6 日；另打开两个官方发布说明，确认按当日具体的 API／模型版本事件入表。逐项复核候选的证据范围和处置，定点重读 PipeSpec、CompleteP、译文评委、Muon、GVM 等决定采用或解释的原始段落；要求移除条件不完整的性能数值。分层抽查综述、通用组件、版本后移、边缘跨日及仅取防护证据的材料；范围不包含全月或非主题论文复验。核查 Ch28、Ch33 实际落盘、邻段和共存边界，通过写后复核。外部日期与历史目录缺口保留，不用结构校验替代本结论。
