# Daily Research — 2024-05-09

**规范：** V3
**窗口：** 2024-05-08 ～ 2024-05-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T05:17:33+08:00

## 1. 结论

vAttention 把 KV 的连续虚拟槽、实际 backing 和本代有效长分开，让计算内核保留原来的连续地址语义。Ch47 已写入派发前映射、回收后请求状态重新提交和细页支持边界。QServe 用累积整数表示和具体 GPU 数据流一起看量化收益，同一 naive KV4 路径在 A100 与 L40S 上并无一致方向。DISCO 的草稿继续信号只是调预算，目标验证独立。还实核了同步客户端日志面和 ChatGLM3 示例参数校验的两处窄版本变化。

原榜 657 个不重复 arXiv ID，其中 New 371、Cross 37、Replacement 249。以约定主题分类作首筛，逐项审定 51 个家族，41 个 New 精确首版、2 个 Cross 精确首版、6 个重要修订和 2 个软件发布或公开合入。深入 19、标准 32，Books 整合 1，已有覆盖 1。用户停止、历史目录与具名原件限制见 §5。整报已通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [05-08 05:53Z News 回放](https://web.archive.org/web/20240508055339id_/https://openai.com/news)、[API 变更](https://developers.openai.com/api/docs/changelog)、[Python 发布](https://pypi.org/pypi/openai/json)。Model Spec 的具名原官宣 17:09Z 落 BJT 05-09 | 已检查 | 早回放与后来交付分开，日期字段冲突与交接见 §5。 |
| SRC-ANTHROPIC | [05-13 News 原回放](https://web.archive.org/web/20240513032545id_/https://www.anthropic.com/news) 内发布记录 05-01→05-10；[Research](https://www.anthropic.com/research) 与 [Python 0.25.8](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.25.8) | 已检查 | 0.25.8 仅同步日志边界，不推运行权限与服务接口变化。 |
| SRC-GOOGLE-AI | [DeepMind Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/blog/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) 04-09→05-10 与 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 04-18→05-14 | 已检查 | AlphaFold 3 的 05-08 定点身份在范围外，未触发已停 Google OpenReview。 |
| SRC-META-AI | [05-09 Blog 原页](https://web.archive.org/web/20240509002121id_/https://ai.meta.com/blog/) 可见 05-02、05-07 RAFT 与 05-08 临床条目；[Engineering 5 月](https://engineering.fb.com/2024/05/)；Llama 3 与 Recipes 主线 | 已检查 | 临床条目排除，RAFT 同论文机制已早公开。Recipes 5 个对象时间未确认窗内发布，具体公开 PR 见 §5。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 04-25→05-11、[p8](https://qwenlm.github.io/page/8/) 前界；Qwen1.5/Qwen-VL 指定主线日内 GitHub 两路均 0 | 已检查 | 仅限目录和主线。 |
| SRC-DEEPSEEK | [作者 V2 05-06 工件](https://github.com/deepseek-ai/DeepSeek-V2/tree/e23eeb51)、[原榜 v1](https://arxiv.org/abs/2405.04434v1)、仓库当窗 README 三项原差分；Coder/MoE 日内 0 | 已检查 | 原文实验/架构和本窗 README 重复展示分开，三项没有合格的新证据。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog) 04-30→05-29；官方站/Cookbook 主分支两路 0 | 已检查 | 当前网站仅覆盖可见部分的早期研究。 |
| SRC-TENCENT-HUNYUAN | 继承用户整源停止，本日无请求 | 受阻 | 需解除原停止或提供可适用原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[正式发布记录](https://docs.z.ai/release-notes/new-released) 起点晚；ChatGLM3/CogVideo/GLM-4 三主线实际各 2/0/0；ChatGLM3 #1201 合并与 exact diff | 受阻 | 已处理一个可读示例事件。仍缺 2024-05 同期公司研究目录。 |
| SRC-BYTEDANCE-SEED | [技术目录](https://seed.bytedance.com/en/public_papers) 2024 论文页 19/18/10/0、博客 2/0；比目录总量 47/52、2/31 | 受阻 | 现可见 05-02 和 05-23 之间未见同日条目；缺余量同期原目录。 |
| SRC-BAIDU-ERNIE | [2024-05 官方记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 05-06 SDK、05-07 服务接口与后续支持列表；ERNIE release/v1.5 日内 0 | 已检查 | 限定已查正式服务页及指定发布分支。 |
| SRC-XIAOMI-MIMO | [官方入口](https://mimo.xiaomi.com/) 与 [初代 v1](https://arxiv.org/abs/2505.07608v1) 为 2025-05 | 不适用 | 登记的模型研究源当时尚未成立。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog) 与 [英文](https://www.minimax.io/blog) 新闻较早 API 的第8–10页依次 6/5/0，目录实际最早 2024-10、2025-02 | 受阻 | 历史原目录未覆盖 2024-05，Agent 技术入口更晚。 |
| SRC-ARXIV | [05-08 完整 CS 原榜](https://web.archive.org/web/20240508155449id_/https://arxiv.org/list/cs/new) 与重复回放、主题分类筛选、具名原版本，明细见[原件记录](../_sources/daily-20240509/SOURCE_EVIDENCE.md#arxiv-原公告和初筛边界) | 已检查 | 覆盖约定主题和本窗可确认事件，不代表非 CS 或所有学科。 |
| 表外：[Microsoft Research](https://www.microsoft.com/en-us/research/publication/vattention-dynamic-memory-management-for-serving-llms-without-pagedattention/) | vAttention 官方技术入口同日报，精确 v1 和 VMM 与实验用于同一候选 | 已检查 | 匹配纸面与实际实现角色，无独立运行。 |
| 表外：[MIT HAN Lab QServe](https://github.com/mit-han-lab/omniserve) | 原 repo 历史按当日定点，提交初始与后续 kernels 分开，用 v1 核算法 | 已检查 | 提交对象不单独证更早公众访问，未重计代码条目。 |
| 表外：[ISPASS 2024 原会议日程](https://ispass.org/ispass2024/program.php) | 美国 EDT 05-07 的 Session V 为 13:15–14:55，位于北京时间 05-08 01:15–02:55；对应 arXiv New #120 | 已检查 | 只查同家族的具名会议，不扩扫其他议程。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic Python SDK 0.25.8](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.25.8) | 2024-05-08 | Anthropic Python 0.25.8 的同步客户端 debug 增加响应头观察面，2+2+1=5 | 深入完成 | 仅报告 |
| [ChatGLM3 #1201](https://github.com/zai-org/ChatGLM3/pull/1201) | 2024-05-08 | ChatGLM3 示例将已知工具参数映射到既有校验路径，2+2+1=5 | 深入完成 | 仅报告 |
| [UniDEC : Unified Dual Encoder and Classifier Training for Extreme Multi-Label Classification](https://arxiv.org/abs/2405.03714v1) | 2024-05-08 | UniDEC 复用标注采样让检索表示和极端标签分类共同训练，2+2+2=6 | 标准完成 | 仅报告 |
| [GOVERN: Gradient Orientation Vote Ensemble for Multi-Teacher Reinforced Distillation](https://arxiv.org/abs/2405.03764v1) | 2024-05-08 | GOVERN 多教师蒸馏比较梯度方向投票与均值蒸馏，2+2+2=6 | 标准完成 | 仅报告 |
| [MoDiPO: text-to-motion alignment via AI-feedback-driven Direct Preference Optimization](https://arxiv.org/abs/2405.03803v1) | 2024-05-08 | 文本动作生成用配对偏好分别核语义与运动合理性，2+2+2=6 | 标准完成 | 仅报告 |
| [Orchestrated Co-scheduling, Resource Partitioning, and Power Capping on CPU-GPU Heterogeneous Systems via Machine Learning](https://arxiv.org/abs/2405.03831v1) | 2024-05-08 | CPU-GPU 作业联合考虑并排执行、资源切分与功率预算，2+2+2=6 | 标准完成 | 仅报告 |
| [Optimizing Hardware Resource Partitioning and Job Allocations on Modern GPUs under Power Caps](https://arxiv.org/abs/2405.03838v1) | 2024-05-08 | 加速器物理分区同时关注共享 LLC/HBM 的串扰与功率上限，2+2+2=6 | 标准完成 | 仅报告 |
| [Conformity, Confabulation, and Impersonation: Persona Inconstancy in Multi-Agent LLM Collaboration](https://arxiv.org/abs/2405.03862v1) | 2024-05-08 | 角色指定后的个人初始意见与多代理合议变化分别验，2+2+3=7 | 深入完成 | 仅报告 |
| [Outlier Gradient Analysis: Efficiently Improving Deep Learning Model Performance via Hessian-Free Influence Functions](https://arxiv.org/abs/2405.03869v1) | 2024-05-08 | 用梯度异常程度筛样本前，区分噪声和有信息的困难样本，2+2+2=6 | 标准完成 | 仅报告 |
| [Trio-ViT: Post-Training Quantization and Acceleration for Softmax-Free Efficient Vision Transformer](https://arxiv.org/abs/2405.03882v1) | 2024-05-08 | 把 ViT 归一、注意和激活做成可配定点硬件路径，2+2+2=6 | 标准完成 | 仅报告 |
| [Out-of-Distribution Adaptation in Offline RL: Counterfactual Reasoning via Causal Normalizing Flows](https://arxiv.org/abs/2405.03892v1) | 2024-05-08 | 离线 RL 用因果转移和候选约束检验另一观察分布，2+2+2=6 | 标准完成 | 仅报告 |
| [MVDiff: Scalable and Flexible Multi-View Diffusion for 3D Object Reconstruction from Single-View](https://arxiv.org/abs/2405.03894v1) | 2024-05-08 | 单图恢复用多视角生成条件及视差结构区别局部合成，2+2+2=6 | 标准完成 | 仅报告 |
| [KV Cache is 1 Bit Per Channel: Efficient Large Language Model Inference with Coupled Quantization](https://arxiv.org/abs/2405.03917v1) | 2024-05-08 | Coupled Quantization 用联合码字编码 KV 通道并学 Fisher 导向重建，3+2+3=8 | 深入完成 | 仅报告 |
| [Long Context Alignment with Short Instructions and Synthesized Positions](https://arxiv.org/abs/2405.03939v1) | 2024-05-08 | SkipAlign 只改变部分训练样本中相对位置，再测短程与长程，3+2+2=7 | 深入完成 | 仅报告 |
| [Simple Drop-in LoRA Conditioning on Attention Layers Will Improve Your Diffusion Model](https://arxiv.org/abs/2405.03958v1) | 2024-05-08 | 用条件 LoRA 对扩散 score 网络的条件入口作受控替换，2+2+2=6 | 标准完成 | 仅报告 |
| [Contextualization with SPLADE for High Recall Retrieval](https://arxiv.org/abs/2405.03972v1) | 2024-05-08 | 用 SPLADE 迭代检索语境降低达到信息覆盖目标的筛查工作，2+1+2=5 | 标准完成 | 仅报告 |
| [Sketch Then Generate: Providing Incremental User Feedback and Guiding LLM Code Generation through Language-Oriented Code Sketches](https://arxiv.org/abs/2405.03998v1) | 2024-05-08 | 良性代码草图在完整生成之前提供可见的结构反馈，2+1+2=5 | 标准完成 | 仅报告 |
| [FlashBack:Efficient Retrieval-Augmented Language Modeling for Long Context Inference](https://arxiv.org/abs/2405.04065v1) | 2024-05-08 | FlashBack 通过后插检索内容保留严格旧前缀，标记微调补表示反差，3+2+2=7 | 深入完成 | 仅报告 |
| [Optimizing Language Model's Reasoning Abilities with Weak Supervision](https://arxiv.org/abs/2405.04086v1) | 2024-05-08 | 自筛推理数据分清弱标签采集、模型自己选及迭代训练，2+2+2=6 | 标准完成 | 仅报告 |
| [COM3D: Leveraging Cross-View Correspondence and Cross-Modal Mining for 3D Retrieval](https://arxiv.org/abs/2405.04103v1) | 2024-05-08 | 3D 检索同时学习跨视图对应与跨模态细粒度匹配，2+2+2=6 | 标准完成 | 仅报告 |
| [Refining Joint Text and Source Code Embeddings for Retrieval Task with Parameter-Efficient Fine-Tuning](https://arxiv.org/abs/2405.04126v1) | 2024-05-08 | 代码文本检索用 PEFT 对比地重对齐表示，2+1+2=5 | 标准完成 | 仅报告 |
| [NOVA: NoC-based Vector Unit for Mapping Attention Layers on a CNN Accelerator](https://arxiv.org/abs/2405.04206v1) | 2024-05-08 | NOVA 在架构侧分别映射非线性与矩阵路径，2+2+2=6 | 标准完成 | 仅报告 |
| [NL2Plan: Robust LLM-Driven Planning from Minimal Text Descriptions](https://arxiv.org/abs/2405.04215v1) | 2024-05-08 | 分开从良性任务文字编译规划状态与实际求解，2+2+2=6 | 标准完成 | 仅报告 |
| [Iterative Experience Refinement of Software-Developing Agents](https://arxiv.org/abs/2405.04219v1) | 2024-05-08 | 用历史软件任务产物复用缩短下一项普通开发中的搜索，2+2+2=6 | 标准完成 | 仅报告 |
| [LTLDoG: Satisfying Temporally-Extended Symbolic Constraints for Safe Diffusion-based Planning](https://arxiv.org/abs/2405.04235v1) | 2024-05-08 | 采样生成的普通仿真轨迹另以明确时序约束检查，2+2+2=6 | 标准完成 | 仅报告 |
| [Federated Learning for Cooperative Inference Systems: The Case of Early Exit Networks](https://arxiv.org/abs/2405.04249v1) | 2024-05-08 | 联邦训练之间共享早退模型，分查退场和资源预算，2+2+2=6 | 标准完成 | 仅报告 |
| [Accelerating Speculative Decoding using Dynamic Speculation Length](https://arxiv.org/abs/2405.04304v1) | 2024-05-08 | DISCO 判断当前草稿是否值得续写，目标核验保持独立，3+2+2=7 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [对应章节](../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数) |
| [Inf-DiT: Upsampling Any-Resolution Image with Memory-Efficient Diffusion Transformer](https://arxiv.org/abs/2405.04312v1) | 2024-05-08 | Inf-DiT 使大图块读取已算 block，比较全局与局部一致，3+2+2=7 | 深入完成 | 仅报告 |
| [DocRes: A Generalist Model Toward Unifying Document Image Restoration Tasks](https://arxiv.org/abs/2405.04408v1) | 2024-05-08 | DocRes 用动态视觉提示区分同一骨干的几类文档修复，2+2+2=6 | 标准完成 | 仅报告 |
| [Fast Exact Retrieval for Nearest-neighbor Lookup (FERN)](https://arxiv.org/abs/2405.04435v1) | 2024-05-08 | FERN 以预切分跳过可证明失去近邻资格的分桶，2+2+2=6 | 标准完成 | 仅报告 |
| [vAttention: Dynamic Memory Management for Serving LLMs without PagedAttention](https://arxiv.org/abs/2405.04437v1) | 2024-05-08 | vAttention 延迟 KV 物理 backing，保内核的连续视图，3+3+3=9 | 深入完成 | 整合 `INFER-PAGED-ATTENTION` [对应章节](../../../../books/part-05-inference-system/47-pagedattention.md#trade-off) |
| [Towards Geographic Inclusion in the Evaluation of Text-to-Image Models](https://arxiv.org/abs/2405.04457v1) | 2024-05-08 | 图像生成的地域表示依赖对照图、评价人口和聚合规则，2+2+2=6 | 标准完成 | 仅报告 |
| [Edit-Your-Motion: Space-Time Diffusion Decoupling Learning for Video Motion Editing](https://arxiv.org/abs/2405.04496v1) | 2024-05-08 | 视频运动编辑拆空间与时间条件并分别验，2+2+2=6 | 标准完成 | 仅报告 |
| [Switchable Decision: Dynamic Neural Generation Networks](https://arxiv.org/abs/2405.04513v1) | 2024-05-08 | 按样本从 token、注意力和 FFN 三处选择推理子路径，2+2+2=6 | 标准完成 | 仅报告 |
| [A Transformer with Stack Attention](https://arxiv.org/abs/2405.04515v1) | 2024-05-08 | Stack Attention 的栈状态依据软操作控制位置读出，3+2+2=7 | 深入完成 | 仅报告 |
| [NaturalCodeBench: Examining Coding Performance Mismatch on HumanEval and Natural User Prompts](https://arxiv.org/abs/2405.04520v1) | 2024-05-08 | NaturalCodeBench 分出实际编程提示的测试用例与公开题表现，2+2+3=7 | 深入完成 | 仅报告 |
| [QServe: W4A8KV4 Quantization and System Co-design for Efficient LLM Serving](https://arxiv.org/abs/2405.04532v1) | 2024-05-08 | QServe 用整数保护范围配合分组量化和 GPU 数据流，3+3+3=9 | 深入完成 | 仅报告 |
| [ChatHuman: Language-driven 3D Human Understanding with Retrieval-Augmented Tool Reasoning](https://arxiv.org/abs/2405.04533v1) | 2024-05-08 | 从普通视觉工具文档检索示例，分步核工具结果的使用，2+2+2=6 | 标准完成 | 仅报告 |
| [A simple theory for training response of deep neural networks](https://arxiv.org/abs/2405.04074v1) | 2024-05-08 | 以可解响应简化近似刻画小网络拟合趋势，2+2+2=6 | 标准完成 | 仅报告 |
| [Group-aware Parameter-efficient Updating for Content-Adaptive Neural Video Compression](https://arxiv.org/abs/2405.04274v1) | 2024-05-08 | 内容适配的视频 codec 需要把组内残差和传递成本分账，2+2+2=6 | 标准完成 | 仅报告 |
| [Parallel Dual-Numbers Reverse AD](https://arxiv.org/abs/2207.03418v3) | 2024-05-08 | 并行反向 AD 增加 fork–join 作业编号偏序和反向解析，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Sub-token ViT Embedding via Stochastic Resonance Transformers](https://arxiv.org/abs/2310.03967v2) | 2024-05-08 | SRT 增加像素插值反例及非 ViT 的窄对照，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [An Experimental Design Framework for Label-Efficient Supervised Finetuning of Large Language Models](https://arxiv.org/abs/2401.06692v2) | 2024-05-08 | SFT 标注预算新加多样性/不确定性混合与第二评价口径，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Skip \n: A Simple Method to Reduce Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2402.01345v5) | 2024-05-08 | 层间读出纠偏在 beam-search 额外比较中核解码配方，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SDDGR: Stable Diffusion-based Deep Generative Replay for Class Incremental Object Detection](https://arxiv.org/abs/2402.17323v2) | 2024-05-08 | 扩散回放的 CLIP 参考支路增加关闭蒸馏的独立对照，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [When to Retrieve: Teaching LLMs to Utilize Information Retrieval Effectively](https://arxiv.org/abs/2404.19705v2) | 2024-05-08 | 检索触发器新增同骨干与流行度阈值的 PopQA 对照，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Federated gradient matching：同标签代表与残差](https://arxiv.org/html/2405.03782v1) | 2024-05-08 | 固定标签下合成数据代表并反馈前轮梯度误差，2+2+2=6 | 标准完成 | 仅报告 |
| [Chunked TD：预测下一感知决定 credit 长度](https://arxiv.org/html/2405.03878v1) | 2024-05-08 | 按预测概率决定是否保留 bootstrap，并保留折扣回报，2+2+2=6 | 标准完成 | 仅报告 |
| [DistGrid：跨分块 ray 的联合训练](https://arxiv.org/html/2405.04416v1) | 2024-05-08 | 保局部 hash grid，按射线整合跨块反传，2+2+2=6 | 标准完成 | 仅报告 |
| [xLSTM：标量状态混合与矩阵记忆的两种执行路径](https://arxiv.org/html/2405.04517v1) | 2024-05-08 | 在同族分开隐藏状态递推与矩阵状态的可并行更新，3+3+2=8 | 深入完成 | 仅报告 |
| [SwiftRL：把表格型 RL 的更新移到近存计算](https://arxiv.org/html/2405.03967v1) | 2024-05-08 | 把固定离线转移样本分块放入近存 DRAM 并执行表格更新，要求同算术与同步设置比较，2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [Anthropic Python SDK 0.25.8](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.25.8)

I-Ant0258。官方 GH release 05-08T00:05:49Z、PyPI 00:06:34.340284Z。精确 0.25.7→0.25.8 #480 在 sync _request debug 发前记录请求方法/URL、响应后由已有 status 路径额外传 response.headers；测试/文档变更分开。静态未证明 headers 格式化后的实际字段、日志读取权限、服务 schema 变动。[实际 v0.25.7→0.25.8](https://github.com/anthropics/anthropic-sdk-python/compare/v0.25.7...v0.25.8) 与 [PyPI](https://pypi.org/project/anthropic/0.25.8/)

仅报告，条件在开启 debug 且设置日志消费方，未推广 SDK 的所有路径。

### [ChatGLM3 #1201](https://github.com/zai-org/ChatGLM3/pull/1201)

I-GLM1201。原 PR 创建 05-08T08:19:26Z 并在 08:30:07Z 合并至 5d32203a。补丁在 openai_api_demo 的已知工具例中确定参数名，读取后仍须工具参数验证，未配置或值校验失败各有提示。能力仅限演示工具静态调用路径。没有一般 schema 参数映射、多工具权限、审计、运行或生产安全证据。[原补丁](https://github.com/zai-org/ChatGLM3/pull/1201.patch) 与 [合并提交](https://github.com/zai-org/ChatGLM3/commit/5d32203a628820b19a8f76eb55bcbabb6c9b06c1)

仅报告，Ch83 工具协议、输入校验与执行权限边界已有，固化示例不改章。

### [UniDEC : Unified Dual Encoder and Classifier Training for Extreme Multi-Label Classification](https://arxiv.org/abs/2405.03714v1)

N11。§3.1–3.3/Fig2、§4/Tables1–2。pick-some-labels 将超大标签空间的对比学习、分类权重及局部同批负例成对使用，推理仍组合检索和分类。只支持所测多标签规模及负采样条件，训练量和部署索引另算。[精确正文](https://arxiv.org/html/2405.03714v1)

仅报告，标签采样接口与常规向量检索分开，任务限定。

### [GOVERN: Gradient Orientation Vote Ensemble for Multi-Teacher Reinforced Distillation](https://arxiv.org/abs/2405.03764v1)

N25。§3、§4/T2。候选 answer selection 的多老师监督先按方向判断再消费；无标签与有标签版本和 teacher ensemble 的路径分开。数学论证有固定向量组合前提，数据是受测问答列表，不能当人工偏好一致性。[精确正文](https://arxiv.org/html/2405.03764v1)

仅报告，反馈和单任务比较的有限经验。

### [MoDiPO: text-to-motion alignment via AI-feedback-driven Direct Preference Optimization](https://arxiv.org/abs/2405.03803v1)

N38。§4.1–4.2/Fig2、§5。MoDiPO 从同 prompt 的生成物评出较好较差动作并进行扩散偏好优化。比较训练样本与评估匹配，不把评分模型的动作偏好当真实动力学或物理安全。[精确正文](https://arxiv.org/html/2405.03803v1)

仅报告，Ch24 的分布采样和 Ch25 的真实时序接口各自保留。

### [Orchestrated Co-scheduling, Resource Partitioning, and Power Capping on CPU-GPU Heterogeneous Systems via Machine Learning](https://arxiv.org/abs/2405.03831v1)

N52。§3.2–4、§5。先在候选分配下估计 co-run slowdown，再寻找在功率帽内的节点分配与切分；实证限受测 CPU/GPU 和 workload，不由最优模型求解推出真实服务尾时延。[精确正文](https://arxiv.org/html/2405.03831v1)

仅报告，现 Ch56 的线上逐请求调度不同，保资源上下文。

### [Optimizing Hardware Resource Partitioning and Job Allocations on Modern GPUs under Power Caps](https://arxiv.org/abs/2405.03838v1)

N54。原系统范围及 Figs2–6。固定 GPU 安排比较 private vs shared memory/cache 配额和功率形状，并观察占用并发变化。共享空间和功耗不是同件资源，数据和模型节奏制约可用并发。[精确正文](https://arxiv.org/html/2405.03838v1)

仅报告，固定所用分区与功率策略的数值样本。

### [Conformity, Confabulation, and Impersonation: Persona Inconstancy in Multi-Agent LLM Collaboration](https://arxiv.org/abs/2405.03862v1)

N67。§§3–4.2/Figs2–4/Tables。按问题先测 agent 独立判断，再按次序开展普通群体讨论并测角色自洽；初始发言与给定偏好非独立，观察到同化与人设漂移。只采合作测量失效，不复述冒充或操作方式，不保证一切拓扑。[精确正文](https://arxiv.org/html/2405.03862v1)

仅报告，Ch82 的角色权限和 Ch66 的试验分组相邻但不换长期机制。

### [Outlier Gradient Analysis: Efficiently Improving Deep Learning Model Performance via Hessian-Free Influence Functions](https://arxiv.org/abs/2405.03869v1)

N71。§3.2–3.3、§§4–5/Fig1/T1–2。影响函数的信息压缩到梯度异常估计，合成真实标记与视觉 noisy-label 任务核纠错，结果取决于采样点和梯度表征。不能仅凭离群直接判错误或应删除。[精确正文](https://arxiv.org/html/2405.03869v1)

仅报告，Ch27 已要求训练数据用途与质量信号分开。

### [Trio-ViT: Post-Training Quantization and Acceleration for Softmax-Free Efficient Vision Transformer](https://arxiv.org/abs/2405.03882v1)

N76。§IV–VI。softmax-free ViT 的可量化算子和加速器流水按各自精度限制测算，保持 PTQ 误差、硬件参数与受测模型形态。部分有效定点近似不证明一般 softmax/attention 不重要。[精确正文](https://arxiv.org/html/2405.03882v1)

仅报告，后端假设和模型专用消融。

### [Out-of-Distribution Adaptation in Offline RL: Counterfactual Reasoning via Causal Normalizing Flows](https://arxiv.org/abs/2405.03892v1)

N83。§III–IV 对比 causal flow 生成不同条件下的转移在离线 RL 中的使用，并保直接拟合基线及已有数据的支持。反事实训练对象依赖结构假设，非线下数据自动证明目标环境效果。[精确正文](https://arxiv.org/html/2405.03892v1)

仅报告，限定静态离线任务。

### [MVDiff: Scalable and Flexible Multi-View Diffusion for 3D Object Reconstruction from Single-View](https://arxiv.org/abs/2405.03894v1)

N84。§3.1–3.2、§4.1/T1/Fig2–3。先规定多视角条件与相机几何后扩散，原测试在 GSO、NeRF-Syn 有不同监督和尺度，无跨场景精确真实几何结论。[精确正文](https://arxiv.org/html/2405.03894v1)

仅报告，区分生成外观、匹配几何和真实场景。

### [KV Cache is 1 Bit Per Channel: Efficient Large Language Model Inference with Coupled Quantization](https://arxiv.org/abs/2405.03917v1)

N93。§3.1–3.2/Figs2–4，§4/Tables1–4。依通道相关性合码字，按敏感性学中心，再测通道组数和中心估计各分支。名义位数不等全运行态预算，码书、保留高精度条目和查表也耗资源；仅 LLaMA/Mistral 与所测任务。[精确正文](https://arxiv.org/html/2405.03917v1)

仅报告，Ch45 低位缓存的误差坐标、核查与物理费用已有约束，记录新实验的狭窄例证。

### [Long Context Alignment with Short Instructions and Synthesized Positions](https://arxiv.org/abs/2405.03939v1)

N102。§3.2/Fig2、§5.1–5.4/Table1–2。短指令插位置间隔而保实际 token 数，依可用长位置基础和经过选择的间隔配置。长窗自身、needle 与原任务正确率分验；插入位置不等新增远端内容或上下文容量。[精确正文](https://arxiv.org/html/2405.03939v1)

仅报告，Ch13 的位置延伸和 Ch29 的训练人口分账保留，原有限对照不定真实上下文上限。

### [Simple Drop-in LoRA Conditioning on Attention Layers Will Improve Your Diffusion Model](https://arxiv.org/abs/2405.03958v1)

N114。§3–4/Fig2/Table1。离散 class 条件和连续 SNR 条件各含低秩接口，比较原条件注入；新增轻量参数有限，但训练基础与全环境延迟不能随响应倍率外推。[精确正文](https://arxiv.org/html/2405.03958v1)

仅报告，按训练条件类型和作者模型保留。

### [Contextualization with SPLADE for High Recall Retrieval](https://arxiv.org/abs/2405.03972v1)

N123。原两种 workflow、Fig1/Tables1–3。对比迭代专业文本相关性标注和搜索状态，成本依语料类别/目标召回与人工侧判定。只支持 RCV1 和试用邮件切片。[精确正文](https://arxiv.org/html/2405.03972v1)

仅报告，留有限相关性分布。

### [Sketch Then Generate: Providing Incremental User Feedback and Guiding LLM Code Generation through Language-Oriented Code Sketches](https://arxiv.org/abs/2405.03998v1)

N137。原 Fig1–4 将可见语言草图和执行程序生成分开，对不同 prompt 是否明确结构作小样例对照。不把好看的草图当代码正确，也不复述任何漏洞、攻击或自动侵入内容。[精确正文](https://arxiv.org/html/2405.03998v1)

仅报告，实际为常规简单编码提示，缺同风险上限验证。

### [FlashBack:Efficient Retrieval-Augmented Language Modeling for Long Context Inference](https://arxiv.org/abs/2405.04065v1)

N171。§3.2–3.5/Figs3–5、§4/Tables1–2/Fig6。周期检索若换前置片段会使旧序列需重算，后插则保原因果前缀；冻结检索器与原主干，用 LoRA 训练 Marking Token 适应新输入组织。运行时收益和语言建模质量分测，直接后插不等语义等价。[精确正文](https://arxiv.org/html/2405.04065v1)

仅报告，Ch45 已给严格追加的前缀复用条件，报告保受测输入顺序取舍。

### [Optimizing Language Model's Reasoning Abilities with Weak Supervision](https://arxiv.org/abs/2405.04086v1)

N180。§3.1–3.4、§§4–5。先 base 建模再筛选候选，训练数据和 PuzzleBen 量尺分开。候选筛选依原模型和有限目标，不给自动真实推理保证。[精确正文](https://arxiv.org/html/2405.04086v1)

仅报告，固定数据与额外生成成本。

### [COM3D: Leveraging Cross-View Correspondence and Cross-Modal Mining for 3D Retrieval](https://arxiv.org/abs/2405.04103v1)

N190。§§3.1–3.3、§4，对比半硬负例、点/多视图和跨模态对应；保有限 3D 测试与检索指标，不推广到真实世界多视图姿态。[精确正文](https://arxiv.org/html/2405.04103v1)

仅报告，原表示和检索任务配对。

### [Refining Joint Text and Source Code Embeddings for Retrieval Task with Parameter-Efficient Fine-Tuning](https://arxiv.org/abs/2405.04126v1)

N203。§3.1–3.3/Fig1、§§4–5。普通代码/文本对在同编码器上比较参数消耗和检索排名，分语言资源和样本长度；检索指标不等生成代码通过。[精确正文](https://arxiv.org/html/2405.04126v1)

仅报告，CodeSearchNet 版本和普通检索证据。

### [NOVA: NoC-based Vector Unit for Mapping Attention Layers on a CNN Accelerator](https://arxiv.org/abs/2405.04206v1)

N235。§III–V，使用向量单元和 NoC 搬运服务 softmax 等非线性，比较实际硬件假设与拟部署关键数据流。仅原加速器模型及选定算组，不推现代 GPU kernel 普遍换算。[精确正文](https://arxiv.org/html/2405.04206v1)

仅报告，硬件和数值限制清晰。

### [NL2Plan: Robust LLM-Driven Planning from Minimal Text Descriptions](https://arxiv.org/abs/2405.04215v1)

N239。原 Figs2–3、Tables1–2，将自然语言构造域/状态交符号求解，与直接 CoT 计划对照。有限家居和玩具任务追 parse/solver 成败，形式可解不代表意图完整或室外执行权限。[精确正文](https://arxiv.org/html/2405.04215v1)

仅报告，Ch79 的可行性、状态与提交守门已有 owner。

### [Iterative Experience Refinement of Software-Developing Agents](https://arxiv.org/abs/2405.04219v1)

N240。§§3.1–3.3/Figs1–2、§4/T1。报告仅使用良性软件生成受控练习的经验索引、候选取舍、淘汰及成本，模型判决不能以同一生成器评分自证。[精确正文](https://arxiv.org/html/2405.04219v1)

仅报告，未采漏洞复现、环境侵入或开放式执行。

### [LTLDoG: Satisfying Temporally-Extended Symbolic Constraints for Safe Diffusion-based Planning](https://arxiv.org/abs/2405.04235v1)

N243。§III、§V。受控扩散提议与逻辑约束评估分工，比较有界任务的目标和可满足性。只保 benign 模拟运动和约束角色，不推广为控制设备安全或实景方案。[精确正文](https://arxiv.org/html/2405.04235v1)

仅报告，Ch26/Ch79 的控制实证分开。

### [Federated Learning for Cooperative Inference Systems: The Case of Early Exit Networks](https://arxiv.org/abs/2405.04249v1)

N249。§3.1–3.3、§4/Figs1–2 联合优化不同 early exits 的学习及设备经网决策；小模型与固定网络边界限定部署效用。[精确正文](https://arxiv.org/html/2405.04249v1)

仅报告，未拿理论收敛代替真实环境速度。

### [Accelerating Speculative Decoding using Dynamic Speculation Length](https://arxiv.org/abs/2405.04304v1)

N277。§§2.2–4、Figs2–4/实验表。用离线目标匹配标签训练轻量 SL 分类器，用草稿 token 的前 k 个概率、分布熵及本轮草拟位置估计继续/停止分数；oracle 只给上界；固定最优 SL 和既有启发式分别比。只在作者所测代码/摘要/指令的生成和固定目标保结果。[精确正文](https://arxiv.org/html/2405.04304v1)

已有覆盖，Ch48 的 verify length 和接受规则分别负责。 `INFER-SPECULATIVE-DECODING` [对应章节](../../../../books/part-05-inference-system/48-speculative-decoding.md#verify-length-不是孤立的固定超参数)

### [Inf-DiT: Upsampling Any-Resolution Image with Memory-Efficient Diffusion Transformer](https://arxiv.org/abs/2405.04312v1)

N283。§§2.1–2.3/Figs2–4、§3/Table1。同一产物用单向块 attention 限制窗口的依赖，减少激活峰值，再用重叠/低分辨率重新对齐全局条件。不能把单向或低峰值当任意比例保真且同等并行。[精确正文](https://arxiv.org/html/2405.04312v1)

仅报告，Ch24 的大图分块输入条件已有 owner，限实测硬件与大小。

### [DocRes: A Generalist Model Toward Unifying Document Image Restoration Tasks](https://arxiv.org/abs/2405.04408v1)

N327。§3.1–3.2/Fig3、§4/T1 控去弯曲、去噪和其他提示条件，比较不同目标对照。恢复成功不等文档语义或 OCR 全恢复。[精确正文](https://arxiv.org/html/2405.04408v1)

仅报告，保持 Ch23 的图像输入和提取证据流程。

### [Fast Exact Retrieval for Nearest-neighbor Lookup (FERN)](https://arxiv.org/abs/2405.04435v1)

N336。原 §§3–5/Figs1–2。Index 结构与 exact kNN 距离边界参与候选缩小，实验受维数、向量数、查询和度量限制；不把速度与 ANN recall 混报。[精确正文](https://arxiv.org/html/2405.04435v1)

仅报告，受测向量检索场景。

### [vAttention: Dynamic Memory Management for Serving LLMs without PagedAttention](https://arxiv.org/abs/2405.04437v1)

N337。§§5.1–5.3、6.1–6.2/Fig7/T3–4。按请求槽稳定虚拟视图与有效长度，调度派发前实际 map；单 token decode 可预期越页，prefill 加载更多。知识主张保普通 CUDA 2 MB 和实验性驱动 64 KB 细页的区别、复用延迟回收与尾部成本。§7 的不同内核/模型倍数不能跨设备外推。[精确正文](https://arxiv.org/html/2405.04437v1)

整合，Ch47 固定虚拟槽与物理内存是否可消费分开，保异步映射、代内有效长及清理触发。 `INFER-PAGED-ATTENTION` [对应章节](../../../../books/part-05-inference-system/47-pagedattention.md#trade-off)

### [Towards Geographic Inclusion in the Evaluation of Text-to-Image Models](https://arxiv.org/abs/2405.04457v1)

N342。原 Fig1/Table1/Figs5–7 给人工标注与不同地区的接近/真实/审美读出，交叉对照显示样本类别与人群角色改变解释。不给跨群体一致真值或文化合格认证。[精确正文](https://arxiv.org/html/2405.04457v1)

仅报告，Ch66 的人口和分布约束。

### [Edit-Your-Motion: Space-Time Diffusion Decoupling Learning for Video Motion Editing](https://arxiv.org/abs/2405.04496v1)

N357。原 Figs2–4/Tab1–2。解耦路径分别读取原内容与拟变运动，作者比较 CLIP/LPIPS 和有限人评；指标或结果观感不等可追踪真实动力学。[精确正文](https://arxiv.org/html/2405.04496v1)

仅报告，受限视频生成任务。

### [Switchable Decision: Dynamic Neural Generation Networks](https://arxiv.org/abs/2405.04513v1)

N361。§3.1–3.3/Fig1、§4/T2–4。以第一层输出驱动策略，按任务收益与计算代价训练跳过选择。BART 摘要与 GLUE 对照分别衡量任务质量、计算量；动态稀疏的批处理、内核调度与真实尾部吞吐须另验。[精确正文](https://arxiv.org/html/2405.04513v1)

仅报告，限实测骨干和任务，Ch17 的迭代深度与这里按样本关闭子模块分别定义。

### [A Transformer with Stack Attention](https://arxiv.org/abs/2405.04515v1)

N362。§3.1–3.6、Tables1–2。把栈状态用于查询可见的先前时间索引，正式语言表达样例、小规模识别和计算成本分别证。对照某些任务不外推一般 Transformer 跳过长期状态。[精确正文](https://arxiv.org/html/2405.04515v1)

仅报告，Ch17 的状态因果资格和 Ch14 的 Attention 读总量分开。

### [NaturalCodeBench: Examining Coding Performance Mismatch on HumanEval and Natural User Prompts](https://arxiv.org/abs/2405.04520v1)

N365。§§2–3/Fig1/T1–2、§4.2–4.4/T3–4。402 题、双语言和实际场景分层，先整理题意再用半自动候选测试和人工补查。固定 greedy pass@1 比 NCB 与 HumanEval 表现，另一 T4 看人工与半自动用例对错程序的区分，不能由榜单差说明所有开发任务或训练污染。旧仓有更早对象/commit，05-08T04:35Z 两次公共回放仍 404，原榜/正文单独证当日本文。[精确正文](https://arxiv.org/html/2405.04520v1)

仅报告，Ch66 已覆盖分布差和 matcher 范围，现专业数据集只作该差异的具体实证。

### [QServe: W4A8KV4 Quantization and System Co-design for Efficient LLM Serving](https://arxiv.org/abs/2405.04532v1)

N369。§§III–VI/IV-A–B、V-B/C、Tables I–IV。per-channel INT8 先约束 [-119,119]，再 INT4/UINT8 组量化以整型重构进 INT8 MMA，FP16 channel scales 在 epilogue。SmoothAttention 的 Q/K 对称缩放是独立支路。A100 与 L40S 的 naive KV4 对 KV8 给相反方向，正确性与部署性能分开验。[精确正文](https://arxiv.org/html/2405.04532v1)

仅报告，Ch49 已处理位宽、数据流和数值限制，具体混合方案与设备账闭在报告。

### [ChatHuman: Language-driven 3D Human Understanding with Retrieval-Augmented Tool Reasoning](https://arxiv.org/abs/2405.04533v1)

N370。§3.2–3.4/Figs2–4、§4.3/T1、§4.5/T6。训练和推理中区分工具挑选与结果融合，检索前先把原论文内容生成成可读工具条目。预测工具、参数、执行和输出 IoU 指标不同，只保普通受控姿态任务，不证明开放执行权限。[精确正文](https://arxiv.org/html/2405.04533v1)

仅报告，Ch83 已区分工具参数约束和结果语义；受限姿态工具链上的证据留此。

### [A simple theory for training response of deep neural networks](https://arxiv.org/abs/2405.04074v1)

C391。§III.1–III.2/Figs1–5。对 ReLU、ELU、噪声和回归改变训练条件测响应衰减，比较简化系统。模型近似不等真实非线性网络所有方向同衰减，原小规模证据不换大模型训练规律。[精确正文](https://arxiv.org/html/2405.04074v1)

仅报告，有限训练响应案例。

### [Group-aware Parameter-efficient Updating for Content-Adaptive Neural Video Compression](https://arxiv.org/abs/2405.04274v1)

C399。原 Figs1–5/T1，比每 GoP 数据 patch 与插入 adapter 的码率失真及传参费用。有限 codec/benchmark 不把局部码率变化外推视频基础模型。[精确正文](https://arxiv.org/html/2405.04274v1)

仅报告，固定码流和版本。

### [Parallel Dual-Numbers Reverse AD](https://arxiv.org/abs/2207.03418v3)

R421。§12.1–12.4/Fig13 与 §13 Haskell 实现。v2 线性的 backpropagator 排序和旧 2205.11368 精确原件均无此次 fork–join 映射。前向作业内顺序与跨作业偏序分开，解析逆转 fork/join，反传合并同源 cotangent；假设嵌套二叉 fork–join，只支持构造/依赖，不证明任意计算图调度、浮点归约位级一致或训练加速。[前版](https://arxiv.org/html/2207.03418v2)、[精确正文](https://arxiv.org/html/2207.03418v3)

仅报告，静态 source transformation 的受限构造不重写 Ch36 的设备 collective 责任。

### [Sub-token ViT Embedding via Stochastic Resonance Transformers](https://arxiv.org/abs/2310.03967v2)

R472。对比 v1 §2/§3，旧稿已有对平移图作特征级组合、序列密集任务和去放大基线。v2 App A T5 采用最后层特征组合尝试三种 ResNet 的 CIFAR-10；App B T7 以普通 bilinear/bicubic resize 高频 ViT 特征对比，NYU-v2 真实目标退化。跟输入集成、插值和监督假设分开，原 T5 文字 5.87% 是错误率相对变化口径，不外推型号/耗时。[前版](https://arxiv.org/html/2310.03967v1)、[精确正文](https://arxiv.org/html/2310.03967v2)

仅报告，现视觉表示章节的分辨率/表征机制上仅留此有限反证。

### [An Experimental Design Framework for Label-Efficient Supervised Finetuning of Large Language Models](https://arxiv.org/abs/2401.06692v2)

R507。v1 §3 已有随机、uncertainty 和 Facility Location，v2 §4.2 Eq4/T3 新增在 45K 预算混合二者；混合成绩在本例介于单项。§4.3/Fig2 另用 805 AlpacaEval prompts，以 GPT-4 Turbo 比 90k 随机基线。与 MMLU/BBH-CoT 精确不同监督和评判，不能推出相同效果或通用半量标注。[前版](https://arxiv.org/html/2401.06692v1)、[精确正文](https://arxiv.org/html/2401.06692v2)

仅报告，Ch27 数据选择分母与 Ch66 评测分布各保现机制。

### [Skip \n: A Simple Method to Reduce Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2402.01345v5)

R520。v4 已有层别选择和幻觉评价。v5 附录新加 T5 使本方法加 beam-search，再与表内外部引用的 beam、DoLa、OPERA 读数同列。两组结果的解码策略、模型与数据须逐列匹配，旧数为引文、不构成同一实现重跑。只保该局部证据，不能认为所有解码器或视觉真实性改善。[前版](https://arxiv.org/html/2402.01345v4)、[精确正文](https://arxiv.org/html/2402.01345v5)

仅报告，已有采样和视觉评价 owner；版本差额不改正文。

### [SDDGR: Stable Diffusion-based Deep Generative Replay for Class Incremental Object Detection](https://arxiv.org/abs/2402.17323v2)

R541。v1 §4.1 已有 CLIP image embedding 输入，不重计方法。v2 §5.4 T7 在 COCO 70+10 切分去 L2 distillation、只比是否加该 embedding，作者报告 1.2 AP 增益并提同类生成多样性代价。限当次预算和类别增量设置，不能由它判长期遗忘、隐私或部署。[前版](https://arxiv.org/html/2402.17323v1)、[精确正文](https://arxiv.org/html/2402.17323v2)

仅报告，回放和蒸馏是原链两条不同机制。

### [When to Retrieve: Teaching LLMs to Utilize Information Retrieval Effectively](https://arxiv.org/abs/2404.19705v2)

R601。v1 已有预测 RET 与触发统计。v2 §4.7/T5 在 Llama-2 7B 下用 PopQA dev set重调 popularity threshold，再在作者的 25% test 子集与 NQ/SQuAD 训练的 Adapt-LLM 比。训练决策不读流行度与基线在目标集调阈值的依赖区分；两个相近得分不证明检索召回、跨库或服务收益相同。[前版](https://arxiv.org/html/2404.19705v1)、[精确正文](https://arxiv.org/html/2404.19705v2)

仅报告，Ch76 检索触发已有阈值和质量边界。

### [Federated gradient matching：同标签代表与残差](https://arxiv.org/html/2405.03782v1)

[原榜 New #29](https://web.archive.org/web/20240508155449id_/https://arxiv.org/list/cs/new#item29)，精确 2405.03782v1。§§III-A/B Algs1–2、IV-D/E TablesV/VI、Fig3。每个参与方为同标签 batch 迭代构造一条梯度匹配代表，并保目标梯度未被代表吸收的残差；服务器消费代表，FedAvg 则聚合更新。四参与方 MLP 的 89.94% 对 90.28% 构成性能反侧，残差在其固定数据和训练预算有益。合成与误差保存有开销，不能由结构推隐私性或一般通信节省。仅报告这项部署方式可比的不同交接对象。

### [Chunked TD：预测下一感知决定 credit 长度](https://arxiv.org/html/2405.03878v1)

[原榜 New #75](https://web.archive.org/web/20240508155449id_/https://arxiv.org/list/cs/new#item75)，精确 2405.03878v1。§§3.1–3.2 Eqs3–4/Alg1、§§4.1–4.3/Figs4–5。用所学交互模型估下一 percept 的概率以选择要压缩的过渡，把省去的奖励按折扣加回；按期望展开成时变 λ，对无环 episodic MDP 的表格情况给出在线/离线更新等价条件。普通仿真、已给 horizon 及学习率下读 credit 改进，模型失准、保留/预计成本和策略变化另验。仅报告受测 credit 机制。

### [DistGrid：跨分块 ray 的联合训练](https://arxiv.org/html/2405.04416v1)

[原榜 New #329](https://web.archive.org/web/20240508155449id_/https://arxiv.org/list/cs/new#item329)，精确 2405.04416v1。§§4.2–4.4 Fig4、§§5.2–5.4 Fig5/Table2。场景切成不重叠 AABB，各分区积分本地射线段，按射线顺序归并以反传整射线。Rubble 的目标 PSNR 与边界质量对照、2 分区到 4 分区通信额外成本只在所测拓扑和数据上成立。未建立任意可延展速率，也未把体积渲染分数当真实环境保障。仅报告。

### [xLSTM：标量状态混合与矩阵记忆的两种执行路径](https://arxiv.org/html/2405.04517v1)

[原榜 New #363](https://web.archive.org/web/20240508155449id_/https://arxiv.org/list/cs/new#item363)，精确 2405.04517v1。§§2.2–2.5、§§4.1–4.2/Figs4–5/Tables2–3。sLSTM 的指数门正规化和 hidden-to-hidden mixing 保留了时间递推，合成长序列 parity 较有针对性；mLSTM 以逐步 key/value 外积保存可读矩阵并按独立 normalizer 读出，允许线性递推的分块或并行计算，单头 state 规模二次于等宽；作者 multi-query associative recall 和有限预训练的质量不证任意扩展。按 v1 原件及本日原榜，现代 NX-AI 原仓仅作同家族链接，源码首公开另归工件事件。仅报告，Ch22 已记录 mLSTM 在后来的 hybrid 计算路径，本次未改变书稿。

### [SwiftRL：把表格型 RL 的更新移到近存计算](https://arxiv.org/html/2405.03967v1)

[原榜 New #120](https://web.archive.org/web/20240508155449id_/https://arxiv.org/list/cs/new#item120)，精确 2405.03967v1。[ISPASS 议程](https://ispass.org/ispass2024/program.php) 同北京时间窗具名报告，保只有 session 范围的时钟，未补造具体讲演分钟。§§3.1–3.2/Fig4 将离线转移数据放到 UPMEM 本地 DRAM，由临近核更新 Q-learning/SARSA 的表项并同步。§§4.1–4.4/Figs5–7 的 FrozenLake、Taxi 主要反映不同核数、FP32 或 INT32 及同步/读取策略，训练质量与 CPU/GPU 的时延分别读。初始 host copy 和结果取回的时间要单列，不能由这个 workload 推神经策略训练或通用加速。仅报告。

## 5. 缺口与下一步

以下为本窗终态保留项，不支持正面证据、Books 或无遗漏断言。补齐对应原件后只定点重开具体项。

- 腾讯混元继续按用户整源停止，无请求。需用户解除原范围，或提供可用原始材料。
- MiniMax 缺 2024-05 同期原目录，Z.ai 公司 Research 同期档案缺失，Seed 缺论文自报量中的 5 项和博客自报量中的 29 项。若相应官方目录出现，重开本窗定点覆盖。
- Meta Recipes 的 RAFT 示例提交对象具有 05-07 20:26/22:55Z 时间，已连到晚于当期的 #569 原公开 PR。没有同期 public push 或已可读技术工件，需同期公开证据才把这套教程当本窗公开工程事件。Meta 05-07 名义日期的 RAFT 机构博客与原论文同核，首份可见回放在下窗，无独立机制差额。

窗外角色交接：OpenAI Model Spec 官宣 05-08T17:09:13Z 及原文回放 17:13Z 均为北京时间 05-09，Python SDK 1.27.0 first wheel 也在下一窗。DeepSeek-V2 的 05-06 原工件与今日论文、README 分为同家族的不同入口。AlphaFold 3 为本日范围外身份，未作技术证据。自然语言编程基准的旧仓库对象存在但当日上午公共捕获返回 404，其可确认论文公开按原公告处理。

## 6. 复核

复核者：`/root/weekly_projects`。

结论：通过

独立核对了北京时间 05-08 两侧实际原榜、三分栏及 657 个唯一 ID、各登记源查询和停止、当日同家族与窗口外角色。对账 §3、§4 的 51 项，逐项核原版本及影响采用的论点，包括 6 组旧新版本及 Anthropic/ChatGLM3 的静态版本边界。复看 vAttention、QServe、DISCO 的实证适用范围和自然代码测试的原仓日期，以及机构政策、超范围专业任务、无技术增量的修订和安全范围的代表性排除。

厘清五项原遗漏并验作者补写的实际正文。N29 的前期残差与四客户端反例、N75 的按预测选择 credit 长度及无环条件、N329 的跨块射线回传与成本、N363 的两个状态布局与执行边界，以及 N120 的实际 UPMEM 与同日 ISPASS，均保在原证据范围。DISCO 的输入勘误为概率、熵与草拟位置；SwiftRL 行为固定离线转移样本的近存更新。R569 的资源/FID 对照早见 v1，R626 官方 v1/v2 规范正文同核，均未重复计。§5 保留未恢复的同期入口与公开时钟，不参与技术主张。

/root 已对首批准入请求定点校准，另独立核了 Books 写前与写后文本。Ch47 L244 单段加来源标记，写前 SHA e952bca3599f6c61、保存后 b52b9cfc32ebe53c，Git index 0a491a5e750d78 保持。前后围绕连续虚拟地址、CUDA 页粒度与后续 LPDDR 的原文仍在，精确 v1 §5.1–5.3 对应原论点。本次独立终审另回读实际段落、邻接内容和索引，未新增 Books。

V3、51 个表证对应及本地链接与锚点通过；报告和来源附录的 Markdown 空白、工作树和索引空白通过。
