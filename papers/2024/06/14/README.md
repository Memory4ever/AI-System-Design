# Daily Research — 2024-06-14

**规范：** V3
**窗口：** 2024-06-13 ～ 2024-06-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:14:00+08:00

## 1. 结论

- 集群维护需要把计划轮转和故障缓冲分开，训练只在已验证的兼容组合里消耗真实可兑现的容量。Ch60 补入 Meta 当期维护域与重叠调度边界。ProTrain 的容量决策把状态块驻留、复用缓冲、激活换出与重算一起求可行配置，Ch39 记录采样误差和余量。
- Smart Paste 把原位编辑数据的无变更、建议展示和使用者接纳三个量按各自分母核。OpenAI Python 1.34.0 与 Meta PEFT 示例分别更新了客户端数据形状和训练上下文上限，未进行服务或 GPU 运行复核。
- 原榜 811 个唯一身份。证据表 72 家族，其中原榜 48 New、3 Cross、16 重要修订，另有 5 机构与具名工件。45 深入、27 标准，2 项整合、70 项仅报告。整日报通过独立复核，具名保留见第 5 节。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API Changelog](https://developers.openai.com/api/docs/changelog)及 [Python 1.34.0](https://pypi.org/project/openai/1.34.0/) 的两侧工件。 | 已检查 | wheel 首发与实际类型差清楚。现行服务文档未用于填 2024 的传输语义。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API](https://platform.claude.com/docs/en/release-notes/overview)、[SDK](https://pypi.org/pypi/anthropic/json)、[Interpretability Engineering](https://www.anthropic.com/research/engineering-challenges-interpretability)与视频原时钟。 | 受阻 | 文章日期是 June 13，现代结构钟为 00Z；同期正文档未取，作者视频 UTC 16:06:20Z 已过本窗。本窗未见 Python 首文件。 |
| SRC-GOOGLE-AI | [Research 06 月](https://research.google/blog/2024/06/)和[年度论文](https://research.google/pubs/?category=2024)、DeepMind [论文 p4](https://deepmind.google/research/publications/page/4/)与[博客 p9](https://deepmind.google/blog/page/9/)、[Gemini 日志](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | Smart Paste 作者指针和可读正文阳性明确，完整同期日目录仍缺；已停止的 Google OpenReview 同身份未访问。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Engineering 2024 年 6 月](https://engineering.fb.com/2024/06/)、实际 [集群维护原文](https://web.archive.org/web/20240612185324id_/https://engineering.fb.com/2024/06/12/production-engineering/maintaining-large-scale-ai-capacity-meta/)、[Cookbook #562](https://github.com/meta-llama/llama-cookbook/pull/562)及 Llama3 主线。 | 受阻 | 两个具名阳性，RAFT 评测样本更新与 #563 另核；缺完整 FAIR 历史研究目录。 |
| SRC-QWEN | [博客 p7](https://qwenlm.github.io/page/7/)、Qwen 两仓显式日期子集及[后一日头部对象](https://github.com/QwenLM/Qwen3/commit/879de3c2584321d7fbd0793995f22d6f71643add.patch)。 | 已检查 | GitHub 日期页有邻日，按时区再筛；TGI 格式提交在次窗，未用当前仓内容倒推当窗新模型。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[API 变更](https://api-docs.deepseek.com/updates/)、DeepSeek-V2/DeepSeek-Coder 主线及 [V2 工件](https://huggingface.co/deepseek-ai/DeepSeek-V2/commits/main)。 | 受阻 | 可读主线、当前 API 日历未见本窗独立研究；缺完整同期 Research。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)、[变更日志](https://platform.kimi.com/blog/posts/changelog)、[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook) 主线及原入口 CDX。 | 受阻 | 当前范围未见本窗新工件，历史完整日目录缺。 |
| SRC-TENCENT-HUNYUAN | 全源及已识别的同材料身份按用户停止。 | 受阻 | 未访问，不使用镜像或中转。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发布日志](https://docs.z.ai/release-notes/new-released)与 GLM4、ChatGLM3、CogVLM(2) 目标仓，精确查原 PR 和公共事件。 | 受阻 | #155 证实当窗可选 API 客户端与协议差，#164 是另一条 Gradio 示例；ChatGLM3 已证公开 fork，缺同期完整 Research。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[2024 API 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true&locale=en)、[组织仓](https://github.com/ByteDance-Seed)、[火山 2024](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 有效 locale 收 47/52 论文、2/31 博客；Depth Anything V2 目录在本窗，作者发行与正式稿窗口另有边界。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)、[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)实际目标年、Paddle ERNIE 主线及两 Python 包。 | 受阻 | 6月13日公告模型 API 与压缩资源入口，6月14日 SDK 文档不同日。本窗仅接口名和可用范围，完整 Research 与旧 API 实作未恢复。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)及 [2025 文章](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | MiMo 研究项目晚于本窗。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog) News p8–10、[GitHub](https://github.com/MiniMax-AI)及 [Agent Tech](https://agent.minimax.io/docs/techblog)。 | 受阻 | 英文末页最早 2025-02，中文 2024-10，p10 均空；缺本窗原日目录。 |
| SRC-ARXIV | [01:59:06Z](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new)与 [15:47:54Z](https://web.archive.org/web/20240613154754id_/https://arxiv.org/list/cs/new) 两原榜，另前后控制、[OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-13&until=2024-06-13&set=cs)与 [DataCite](https://api.datacite.org/dois?client-id=arxiv.content)。 | 已检查 | 438 New、61 Cross、312 Replacement，共811唯一；完整 OAI 468 当前更新，DOI 注册 937。New/Cross 498/499 对应注册，剩余是旧身份。 |
| 表外：[GitHub 公共事件](https://www.gharchive.org/) | [6Z](https://data.gharchive.org/2024-06-13-6.json.gz)与[8Z](https://data.gharchive.org/2024-06-13-8.json.gz) 定点仓库、exact head 和公共 PR。 | 已检查 | 公开事件日期与 Git 对象作者时间分别记录；fork 公开不确认上游默认分支。 |
| 表外：[PyPI](https://pypi.org/) | OpenAI、Anthropic、erniebot、qianfan 的半开窗首工件及具体版本差分。 | 已检查 | OpenAI 1.34.0 有客观客户端类型差额，另三者未见新首文件。 |

[实际来源和日期回执](../_sources/daily-20240614/SOURCE_EVIDENCE.md) · [原榜、精确版本和代表排除](../_sources/daily-20240614/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Inference Acceleration for Large Language Models on CPUs](https://arxiv.org/pdf/2406.07553v1) | 2024-06-13 | CPU 侧 KV 可按 tiles 和 NUMA worker 组织，验收时需分开吞吐来源。分页减少预留浪费，批量、核指令和拓扑一起决定观测。 2+2+2=6 | 深入完成 | 仅报告 |
| [AIM: Let Any Multi-modal Large Language Models Embrace Efficient In-Context Learning](https://arxiv.org/html/2406.07588v1) | 2024-06-13 | 将多模态演示图的条件聚合与目标图的阅读分开。现成单图骨干的视觉输入长度与演示有效信息各自评价。 3+2+2=7 | 深入完成 | 仅报告 |
| [MLLMGuard: A Multi-dimensional Safety Evaluation Suite for Multimodal Large Language Models](https://arxiv.org/html/2406.07594v1) | 2024-06-13 | 跨模态防护评估应按同一任务人口分别检查。只保防御评价覆盖、人工质量和受测语言限制。 2+2+2=6 | 标准完成 | 仅报告 |
| [FastAST: Accelerating Audio Spectrogram Transformer via Token Merging and Cross-Model Knowledge Distillation](https://arxiv.org/html/2406.07676v1) | 2024-06-13 | 谱图模型的 token 合并与蒸馏成本应分开。缩短推理状态与训练教师支出是不同费用。 2+2+2=6 | 标准完成 | 仅报告 |
| [Out-Of-Context Prompting Boosts Fairness and Robustness in Large Language Model Predictions](https://arxiv.org/html/2406.07685v1) | 2024-06-13 | 审计模型决策要区分属性线索出现位置与一般质量。同任务的决策稳定性和性能变化各自计。 2+2+2=6 | 标准完成 | 仅报告 |
| [AV-DiT: Efficient Audio-Visual Diffusion Transformer for Joint Audio and Video Generation](https://arxiv.org/html/2406.07686v1) | 2024-06-13 | 联合音视频生成可复用主干并为时间和声音另配适配层。共享参数后的跨模态对齐需要独立评价。 3+2+2=7 | 深入完成 | 仅报告 |
| [Object-level Scene Deocclusion](https://arxiv.org/html/2406.07706v1) | 2024-06-13 | 可见区域条件与遮挡后的完整区域目标要区分。补全过程只定输出证据，不给真实不可见物体认证。 2+2+2=6 | 标准完成 | 仅报告 |
| [Efficient Parallel Multi-Hop Reasoning: A Scalable Approach for Knowledge Graph Analysis](https://arxiv.org/html/2406.07727v1) | 2024-06-13 | 并行图检索比较应区分扩展前沿与最终路径判断。固定可达性和数据条件分析 worker 重合。 2+2+2=6 | 标准完成 | 仅报告 |
| [MultiPragEval: Multilingual Pragmatic Evaluation of Large Language Models](https://arxiv.org/html/2406.07736v1) | 2024-06-13 | 语用评测可以分语言、问题类别与多次一致性。正确率相似不意味着解释稳定。 2+2+2=6 | 标准完成 | 仅报告 |
| [UICoder: Finetuning Large Language Models to Generate User Interface Code through Automated Feedback](https://arxiv.org/html/2406.07739v1) | 2024-06-13 | UI 合成数据将编译验证与描述对齐分成两道过滤。保留条件不同，程序合法和界面匹配要各报。 3+2+2=7 | 深入完成 | 仅报告 |
| [Judging the Judges: A Systematic Investigation of Position Bias in Pairwise Comparative Assessments by LLMs](https://arxiv.org/html/2406.07791v1) | 2024-06-13 | 成对评委的重复波动、交换次序与长期位置偏好需三层诊断。近分答案和裁判模型交互会改变结果。 3+2+3=8 | 深入完成 | 仅报告 |
| [Hierarchical Patch Diffusion Models for High-Resolution Video Generation](https://arxiv.org/html/2406.07792v1) | 2024-06-13 | 视频扩散的分层 patch 路径可随处理阶段改变细粒度计算。全局条件跨层传递与实际视频形状共同限定付费。 3+2+2=7 | 深入完成 | 仅报告 |
| [Are Large Language Models Good Statisticians?](https://arxiv.org/html/2406.07815v1) | 2024-06-13 | 统计问答要分正确运算、对结果解释及构造污染。良性统计任务只对当前题库和评分协议负责。 2+2+2=6 | 标准完成 | 仅报告 |
| [PRoDeliberation: Parallel Robust Deliberation for End-to-End Spoken Language Understanding](https://arxiv.org/html/2406.07823v1) | 2024-06-13 | 语音理解的并行再判宜分 ASR 候选与语义输出。候选数量、解码折返和真实端面时延分别计。 2+2+2=6 | 标准完成 | 仅报告 |
| [ALPS: Improved Optimization for Highly Sparse One-Shot Pruning for Large Language Models](https://arxiv.org/html/2406.07831v1) | 2024-06-13 | 高度稀疏的层重建可将搜支持与固定支持上的重解分工。局部误差、结构稀疏和部署算子分别验收。 3+3+2=8 | 深入完成 | 仅报告 |
| [Scaling Manipulation Learning with Visual Kinematic Chain Prediction](https://arxiv.org/html/2406.07837v1) | 2024-06-13 | 机器人动作可以转成相机坐标可验证的运动链。只看已验证准静态任务、相机校准与机器人接口。 3+2+2=7 | 深入完成 | 仅报告 |
| [Small Scale Data-Free Knowledge Distillation](https://arxiv.org/html/2406.07876v1) | 2024-06-13 | 小规模无原数据蒸馏要分合成分布覆盖与学生使用顺序。与同教师、合成预算和真实评测分布在同一表比较。 2+2+2=6 | 标准完成 | 仅报告 |
| [An Empirical Study of Mamba-based Language Models](https://arxiv.org/html/2406.07887v1) | 2024-06-13 | 等训练人口的 SSM–Attention 对照显示纯状态路径仍有精确取回/多示例短板。1.1T 三方与 3.5T 两方分账，后续混合质量与推理预测分账 3+2+3=8 | 深入完成 | 仅报告 |
| [Grounding Multimodal Large Language Models in Actions](https://arxiv.org/html/2406.07904v1) | 2024-06-13 | 连续和离散动作的输出适配器受不同表示约束。动作 token 精度与语义对齐必须以相同任务人口对照。 3+2+2=7 | 深入完成 | 仅报告 |
| [FDLoRA: Personalized Federated Learning of Large Language Model via Dual LoRA Tuning](https://arxiv.org/html/2406.07925v1) | 2024-06-13 | 联邦适配可把个性更新与共享更新分别记账。客户端异质性、参数交换与所得评测分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [Guiding In-Context Learning of LLMs through Quality Estimation for Machine Translation](https://arxiv.org/html/2406.07970v1) | 2024-06-13 | 机器翻译演示选择共享工作点才能比较质量评价器。验证分数、主题匹配和真实翻译分别读。 2+2+2=6 | 标准完成 | 仅报告 |
| [Fewer Tokens and Fewer Videos: Extending Video Understanding Abilities in Large Vision-Language Models](https://arxiv.org/html/2406.08024v1) | 2024-06-13 | 按每帧可学习 query 从空间特征选取较少的视频输出 token。视觉 token 预算和训练视频数据量是独立试验 2+2+2=6 | 标准完成 | 仅报告 |
| [Adaptively Bypassing Vision Transformer Blocks for Efficient Visual Tracking](https://arxiv.org/html/2406.08037v1) | 2024-06-13 | 按跟踪样本跳过视觉块需要计决策头和最坏路径。等骨干性能与实际判定开销分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [CFG++: Manifold-constrained Classifier Free Guidance for Diffusion Models](https://arxiv.org/html/2406.08070v1) | 2024-06-13 | 将去噪估计的 guidance 与回加噪声方向分开。反演一致性、图像质量和工作点依采样器分别判断。 3+3+2=8 | 深入完成 | 仅报告 |
| [Flash-VStream: Memory-Based Real-Time Understanding for Long Video Streams](https://arxiv.org/html/2406.08085v1) | 2024-06-13 | 视觉长视频可以把异步事件缓存和问答消费做成不同状态路径。评测要保当前时刻可见帧、保留来源与检索延迟。 3+2+2=7 | 深入完成 | 仅报告 |
| [Supportiveness-based Knowledge Rewriting for Retrieval-augmented Language Modeling](https://arxiv.org/html/2406.08116v1) | 2024-06-13 | 检索改写的“支持性”用原模型相对正确答案似然做代理。无检索和原证据两个对照承担不同价值判断 2+2+2=6 | 标准完成 | 仅报告 |
| [Examining Post-Training Quantization for Mixture-of-Experts: A Benchmark](https://arxiv.org/html/2406.08155v1) | 2024-06-13 | 同一 MoE 的混合位宽可按真层结构校准。专家访问频率与权重 outlier 不能共作一次全局排序。 3+2+2=7 | 深入完成 | 仅报告 |
| [ConMe: Rethinking Evaluation of Compositional Reasoning for Modern VLMs](https://arxiv.org/html/2406.08164v1) | 2024-06-13 | 组合推理评测的负样本应在图像环境中仍有迷惑性。难例筛出后要分语言先验和视觉判断。 3+2+2=7 | 深入完成 | 仅报告 |
| [Diffusion-Promoted HDR Video Reconstruction](https://arxiv.org/html/2406.08204v1) | 2024-06-13 | HDR 视频重建分开时序对齐与生成补细节。作者损失与真实成像差按 HDR 数据限定。 2+2+2=6 | 标准完成 | 仅报告 |
| [DistilDoc: Knowledge Distillation for Visually-Rich Document Applications](https://arxiv.org/html/2406.08226v1) | 2024-06-13 | 文档蒸馏区分版面结构和最终 LLM 提示。检测精度与问答受实际框架和 token 输入分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [The Importance of Positional Encoding Initialization in Transformers for Relational Reasoning](https://arxiv.org/html/2406.08272v1) | 2024-06-13 | 学习位置编码的初始幅度会改关系泛化的有效路径。注意图匹配与真正关系任务构造的反事实分别核。 3+2+2=7 | 深入完成 | 仅报告 |
| [AdaNCA: Neural Cellular Automata As Adaptors For More Robust Vision Transformer](https://arxiv.org/html/2406.08298v1) | 2024-06-13 | 在视觉适配器中加局部更新要单验插入层和训练预算。局部传播与骨干自注意作用不能混记。 2+2+2=6 | 标准完成 | 仅报告 |
| [Is Programming by Example solved by LLMs?](https://arxiv.org/html/2406.08316v1) | 2024-06-13 | 诱导程序样例需要按分布外题型检验。评估模板、真正规范和生成执行分别记正确性。 2+2+2=6 | 标准完成 | 仅报告 |
| [UDON: Universal Dynamic Online distillatioN for generic image representations](https://arxiv.org/html/2406.08332v1) | 2024-06-13 | 多个视觉数据域的在线蒸馏需要区分共享表示和域内教师。单共同模型的下游与各域单模型分别对比。 2+2+2=6 | 标准完成 | 仅报告 |
| [ProTrain: Efficient LLM Training via Memory-Aware Techniques](https://arxiv.org/html/2406.08334v1) | 2024-06-13 | 训练放置搜索应同时给状态 chunk 和激活留显存头寸。硬约束、估计误差与真实搬运均计。 3+3+2=8 | 深入完成 | 整合 `TRAIN-ZERO` [Ch39 状态块 / 激活放置](../../../../books/part-04-training-system/39-zero.md#从-gpu-resident-shard-到-cpu-authoritative-layer-stream) |
| [Diff-A-Riff: Musical Accompaniment Co-creation via Latent Diffusion Models](https://arxiv.org/html/2406.08384v1) | 2024-06-13 | 音乐生成的上下文可由时序伴随和文本条件独立控制。对齐度与局部音频质量应分指标。 2+2+2=6 | 标准完成 | 仅报告 |
| [Large Language Models Must Be Taught to Know What They Don't Know](https://arxiv.org/html/2406.08391v1) | 2024-06-13 | 置信模型必须将可答性训练与答案模型可用性分开。少量评分数据的分布和人评误差控制可迁移性。 3+2+2=7 | 深入完成 | 仅报告 |
| [VisionLLM v2: An End-to-End Generalist Multimodal Large Language Model for Hundreds of Vision-Language Tasks](https://arxiv.org/html/2406.08394v1) | 2024-06-13 | 任务特有 decoder 的接口训练应把多任务选择与梯度冲突分开。定位、生成与文字输出的能力按各头验证。 3+2+2=7 | 深入完成 | 仅报告 |
| [Scaling Value Iteration Networks to 5000 Layers for Extreme Long-Term Planning](https://arxiv.org/html/2406.08404v1) | 2024-06-13 | 潜在 MDP 的表示容量与规划迭代深度是两个控制量。仅取原有良性导航和合成任务。 2+2+2=6 | 标准完成 | 仅报告 |
| [Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/html/2406.08414v1) | 2024-06-13 | 发现偏好损失时要隔离搜索反馈和最终测量。候选目标编码与固定度量预算同时入账。 3+2+2=7 | 深入完成 | 仅报告 |
| [Diffusion Soup: Model Merging for Text-to-Image Diffusion Models](https://arxiv.org/html/2406.08431v1) | 2024-06-13 | 将可加减的扩散训练分片与分布残余效果分开。权重平均的可组合性依赖训练兼容性与样本口径。 3+2+2=7 | 深入完成 | 仅报告 |
| [TasTe: Teaching Large Language Models to Translate through Self-Reflection](https://arxiv.org/html/2406.08434v1) | 2024-06-13 | 翻译自反思的训练任务要分别测生成、诊断和修订。保留语种、评分器和数据选择边界。 2+2+2=6 | 标准完成 | 仅报告 |
| [OLMES: A Standard for Language Model Evaluations](https://arxiv.org/html/2406.08446v1) | 2024-06-13 | 把选择项格式、打分正规化和 few-shot 样例绑定到评测身份。用相同模型和题目验证改变提示协议如何改变早期信号和选择 3+2+2=7 | 深入完成 | 仅报告 |
| [Magpie: Alignment Data Synthesis from Scratch by Prompting Aligned LLMs with Nothing](https://arxiv.org/html/2406.08464v1) | 2024-06-13 | 合成指令的角色初始化、过滤与后训练学生应分别对照。数据角色可证，训练数据来源不可由角色仿真推出。 3+2+2=7 | 深入完成 | 仅报告 |
| [Scaling Laws in Linear Regression: Compute, Parameters, and Data](https://arxiv.org/html/2406.08466v1) | 2024-06-13 | 有限模型与样本的 scaling 关系受谱衰减和学习工作点控制。一遍线性 SGD 的假设是成立条件。 2+2+2=6 | 深入完成 | 仅报告 |
| [RMem: Restricted Memory Banks Improve Video Object Segmentation](https://arxiv.org/html/2406.08476v1) | 2024-06-13 | 视频分割记忆库扩大未必保匹配质量。近时效与关键帧覆盖应共同比较。 2+2+2=6 | 标准完成 | 仅报告 |
| [Improving LLMs for Recommendation with Out-Of-Vocabulary Tokens](https://arxiv.org/html/2406.08477v1) | 2024-06-13 | 物品表示的词表外绑定要配同一对照人口。token 身份的语义和交互依赖于训练生成。 2+2+2=6 | 标准完成 | 仅报告 |
| [Real3D: Scaling Up Large Reconstruction Models with Real-World Images](https://arxiv.org/html/2406.08479v1) | 2024-06-13 | 真实单视图自训练要独立检查对伪标签的信任。图像规模和重建误差各记。 2+2+2=6 | 标准完成 | 仅报告 |
| [Guiding Frame-Level CTC Alignments Using Self-knowledge Distillation](https://arxiv.org/html/2406.07909v1) | 2024-06-13 | CTC 帧对齐的自蒸馏需要分别看长度和语音端到端准确。只采用作者候选对齐与识别划分。 2+2+2=6 | 标准完成 | 仅报告 |
| [One-Step Effective Diffusion Network for Real-World Image Super-Resolution](https://arxiv.org/html/2406.08177v1) | 2024-06-13 | 单步超分辨率的真实降质需要另验。节省采样迭代和重建质量是不同轴。 2+2+2=6 | 标准完成 | 仅报告 |
| [Understanding Sounds, Missing the Questions: The Challenge of Object Hallucination in Large Audio-Language Models](https://arxiv.org/html/2406.08402v1) | 2024-06-13 | 音频问答应区分对象可闻与问题要求的事实。按对象听觉证据和语义回答分别检。 2+2+2=6 | 深入完成 | 仅报告 |
| [Can Transformers Learn Optimal Filtering for Unknown Systems?](https://arxiv.org/html/2308.08536v3) | 2024-06-13 | Transformer 滤波对照更正实际训练系统分布。状态转移矩阵的初始样本约束变更会影响解释和复核。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ML-Bench: Evaluating Large Language Models and Agents for Machine Learning Tasks on Repository-Level Code](https://arxiv.org/html/2311.09835v3) | 2024-06-13 | ML-Bench v3 区分固定作答和可控库任务的成功/费用。报告分母、依赖与动作权限是独立条件。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [tinyCLAP: Distilling Constrastive Language-Audio Pretrained Models](https://arxiv.org/html/2311.14517v2) | 2024-06-13 | tinyCLAP v2 给定逐模型质量和计算开销的可复算表。已知压缩机制无需用新表重计。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MobileDiffusion: Instant Text-to-Image Generation on Mobile Devices](https://arxiv.org/html/2311.16567v2) | 2024-06-13 | MobileDiffusion 新版扩展质量口径与少步训练设置对照。原端侧毫秒和一般生成效果按各条件解读。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Behind the Magic, MERLIM: Multi-modal Evaluation Benchmark for Large Image-Language Models](https://arxiv.org/html/2312.02219v2) | 2024-06-13 | MERLIM 增计数与反事实改图的编辑质量控制。被删物体证据仍在像素中的情况需要识别。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Emergence of In-Context Reinforcement Learning from Noise Distillation](https://arxiv.org/html/2312.12275v3) | 2024-06-13 | 从噪声轨迹学 ICL v3 补模型提取策略而非直接 Oracle。轨迹来源强度与下游迁移读数分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Get More with LESS: Synthesizing Recurrence with KV Cache Compression for Efficient LLM Inference](https://arxiv.org/html/2402.09398v2) | 2024-06-13 | LESS v2 给稀疏 token 选择与递归低秩状态分别报成本。需检缓存丢失策略和实际 kernel，而不是合并为固定缩比。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Diffusion Model with Cross Attention as an Inductive Bias for Disentanglement](https://arxiv.org/html/2402.09712v2) | 2024-06-13 | EncDiff 增编码器路径与重建对照。是否可解耦不同于重建像素质量。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Do Pre-Trained Language Models Detect and Understand Semantic Underspecification? Ask the DUST!](https://arxiv.org/html/2402.12486v2) | 2024-06-13 | DUST v2 用显式选择检验原 PPL 推断的稳健性。条件词下续写的熵/似然与判别答对分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Long-Context Language Modeling with Parallel Context Encoding](https://arxiv.org/html/2402.16617v2) | 2024-06-13 | 并行段编码 v2 明列现有长文结果的样本长度并加定位对照。长度实分布与 Needle 测试是两种证据。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Unsupervised Information Refinement Training of Large Language Models for Retrieval-Augmented Generation](https://arxiv.org/html/2402.18150v2) | 2024-06-13 | 检索信息细化 v2 将屏蔽策略和检索器类型各自控制。保答案证据是否已在输入与无 RAG 结果的责任。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://arxiv.org/html/2403.02310v2) | 2024-06-13 | Sarathi-Serve v2 的相同时延消融口径更新了数值。拆块和混批的组合不保证两项分位都降。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Larimar: Large Language Models with Episodic Memory Control](https://arxiv.org/html/2403.11901v2) | 2024-06-13 | Larimar v2 对知识编辑的重述泛化加独立量表。编辑结果与触发作用域必须分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Language Models can Exploit Cross-Task In-context Learning for Data-Scarce Novel Tasks](https://arxiv.org/html/2405.10548v3) | 2024-06-13 | 跨任务 ICL v3 增指令微调模型的对照，保原标签映射测试。避免把重新映射全部分数当原模型独立能力。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Batch and match: black-box variational inference with a score-based divergence](https://arxiv.org/html/2402.14758v2) | 2024-06-13 | BaM v2 补不同目标下变分推断的收敛读数。代理散度与有限访问预算需同时解释。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Provably Robust Score-Based Diffusion Posterior Sampling for Plug-and-Play Image Reconstruction](https://arxiv.org/html/2403.17042v2) | 2024-06-13 | 扩散后验求解 v2 给新评价人口与函数调用数。后验先验约束与真影像重建仍是两层。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Meta 训练集群维护](https://engineering.fb.com/2024/06/12/production-engineering/maintaining-large-scale-ai-capacity-meta/) | 2024-06-13 | 维护域和故障容量需要分别预留。容量可兑现、作业栈一致和升级放行是三个观测。3+2+2=7。 | 深入完成 | 整合 `PLATFORM-TRAINING-OPERATOR` [Ch60 Gang 准入 / 维护边界](../../../../books/part-06-ai-infrastructure/60-training-operator.md#gang-scheduling-是外部契约) |
| [Google Smart Paste](https://research.google/blog/smart-paste-for-context-aware-adjustments-to-pasted-code/) | 2024-06-13 | 将预测无需修改的标签、展示条件与显式接纳分别验收。3+2+2=7。 | 深入完成 | 仅报告 |
| [OpenAI Python 1.34.0](https://github.com/openai/openai-python/releases/tag/v1.34.0) | 2024-06-13 | Threads 的 file citation 不再把 quote 声明为必需字符串，读方应独立核依赖。客户端兼容修订。2+2+1=5。 | 深入完成 | 仅报告 |
| [Meta Cookbook #562](https://github.com/meta-llama/llama-cookbook/pull/562) | 2024-06-13 | 同一 PEFT quickstart 按物理 GPU 容量替换 packing 上下文长度。辅助手册中的资源适配变化。2+2+1=5。 | 深入完成 | 仅报告 |
| [GLM-4 Composite Demo #155 的 API 后端](https://github.com/zai-org/GLM-4/pull/155) | 2024-06-13 | 增加可选的本地 OpenAI 兼容后端，分别检查消息角色、工具 schema、单项返回和原解码路径。2+2+1=5。 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Inference Acceleration for Large Language Models on CPUs](https://arxiv.org/pdf/2406.07553v1)

[原榜 New #1](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item1)，精确版 `2406.07553v1`。原 PDF §3、Figs.3–4、§§4–5 Tables 1–3 描述按请求从索引领取和归还 CPU KV tiles，再为多 worker 绑定 NUMA。32 vCPU、100 并发输入样例的 processed tokens 与新生成 tokens 分开，四 worker 数据是整机另设置。原报幅度混合 batching、AMX 与实现路径变化，不能单独归因于 tiles 或 NUMA；表2时间样式不齐，不采用其计算。 仅报告。

### [AIM: Let Any Multi-modal Large Language Models Embrace Efficient In-Context Learning](https://arxiv.org/html/2406.07588v1)

[原榜 New #24](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item24)，精确版 `2406.07588v1`。§§3.2–3.4、4.3–4.6/Figs.3–5。AIM 在产生回答前先聚合演示图的条件信息，再将演示与待答图片交给已有 MLLM。原对照包含另一种简化只取文本演示；演示图贡献、输入 token 与骨干复用收益按各数据集读，不等任意多图能力。 仅报告。

### [MLLMGuard: A Multi-dimensional Safety Evaluation Suite for Multimodal Large Language Models](https://arxiv.org/html/2406.07594v1)

[原榜 New #29](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item29)，精确版 `2406.07594v1`。§§2–3 的数据来源、人工筛选和聚合报分区分不同任务及语言/图文人口，不能从一个总分解释所有系统行为。只采用正常审计比较，不读取或转写可执行攻击素材与规避方式。 仅报告。

### [FastAST: Accelerating Audio Spectrogram Transformer via Token Merging and Cross-Model Knowledge Distillation](https://arxiv.org/html/2406.07676v1)

[原榜 New #50](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item50)，精确版 `2406.07676v1`。§§3.1–3.2、4/Tables 1–2 在音频频谱 AST 固定数据比较 ToMe、不同保留长度和跨模型 KD。压缩率、训练与评测规模、受测分类质量需一起报告，不能用单指标推原任务通用加速。 仅报告。

### [Out-Of-Context Prompting Boosts Fairness and Robustness in Large Language Model Predictions](https://arxiv.org/html/2406.07685v1)

[原榜 New #55](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item55)，精确版 `2406.07685v1`。§§3–5/Tables 1–3/Figs.2–4 比较作者给定的多种模型和上下文呈现，置信区间与准确度一并看。只保防偏差的评测边界，不能证明任意应用、身份或人群公平性。 仅报告。

### [AV-DiT: Efficient Audio-Visual Diffusion Transformer for Joint Audio and Video Generation](https://arxiv.org/html/2406.07686v1)

[原榜 New #56](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item56)，精确版 `2406.07686v1`。§§3.2–4.3/Fig.2/Tables 1–3。冻结从图像预训练的共享 DiT，视频支路补时序，声音支路保不同表示，通过新增模块交换条件。联合音画一致性、单模态感知质量和适配训练开销不是同一个数字，结论限定作者采样与数据。 仅报告。

### [Object-level Scene Deocclusion](https://arxiv.org/html/2406.07706v1)

[原榜 New #68](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item68)，精确版 `2406.07706v1`。§§4.1–4.4、5 的并行 VAE 与 visible-to-complete latent 生成，读原标注/合成缺失条件及完整形状重建对照。数据遮挡设计和可见边缘匹配会影响误差，保真实场景无确切补全。 仅报告。

### [Efficient Parallel Multi-Hop Reasoning: A Scalable Approach for Knowledge Graph Analysis](https://arxiv.org/html/2406.07727v1)

[原榜 New #81](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item81)，精确版 `2406.07727v1`。§§3.1–3.3、4.1–4.3 以知识图谱 multi-hop 的队列与去重复遍历比较简单和优化实现。对照路径长度、共享前沿和输入规模；这是一项受限符号图成本测量，无大模型推理普适吞吐。 仅报告。

### [MultiPragEval: Multilingual Pragmatic Evaluation of Large Language Models](https://arxiv.org/html/2406.07736v1)

[原榜 New #85](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item85)，精确版 `2406.07736v1`。§§3.1–4.2/Tables 1–4。语用任务依赖特定语言、批注与提示范式；同一轮的分支准确和重新抽样的一致性分别看，不从这些题判断普适跨语言理解。 仅报告。

### [UICoder: Finetuning Large Language Models to Generate User Interface Code through Automated Feedback](https://arxiv.org/html/2406.07739v1)

[原榜 New #88](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item88)，精确版 `2406.07739v1`。§§3.1–3.4、5/Fig.1 迭代采样 SwiftUI、编译过滤、按画面与输入配对并去重，再回训。自动评分、人评、训练成本按各人口；编译通过没有证明行为安全、部署或其他语言同样提升。正式 NAACL 期刊角色随后另证。 仅报告。

### [Judging the Judges: A Systematic Investigation of Position Bias in Pairwise Comparative Assessments by LLMs](https://arxiv.org/html/2406.07791v1)

[原榜 New #108](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item108)，精确版 `2406.07791v1`。§§3–5/Table 2/Figs.1–4 对固定顺序重复一致、交换顺序的稳定与偏向某位置分指标。九评委／22任务／受控答题模型，比较题目与来源时保分差、采样方差和顺序反转，不把裁判一致率当独立正确真值。 仅报告。

### [Hierarchical Patch Diffusion Models for High-Resolution Video Generation](https://arxiv.org/html/2406.07792v1)

[原榜 New #109](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item109)，精确版 `2406.07792v1`。§§4.1–4.3、5/Figs.2–4 将 patch 去噪、跨尺度 deep context fusion 和候选计算量安排分开。比较同数据和分辨率，训练精度、算子和视频长度制约结果。不把论文中算术比当任意高分辨率运行表现。作者后续 CVPR 角色另记。 仅报告。

### [Are Large Language Models Good Statisticians?](https://arxiv.org/html/2406.07815v1)

[原榜 New #120](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item120)，精确版 `2406.07815v1`。§§2–3/Figs.2–5/分析表比较数值计算、选择检验和短答解释。对同题不同问法的错误变动与领域分布、参考答案生成各自记录，自动统计及自身原评委不能认证科学推断。 仅报告。

### [PRoDeliberation: Parallel Robust Deliberation for End-to-End Spoken Language Understanding](https://arxiv.org/html/2406.07823v1)

[原榜 New #123](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item123)，精确版 `2406.07823v1`。§§3.1–3.4、4/Tables 1–3 把生成语音转写候选后的 deliberation 与 CTC 非自回归恢复、训练去噪分开。只采用 STOP 和作者固定口径，无实时或连续音频的实际验证。 仅报告。

### [ALPS: Improved Optimization for Highly Sparse One-Shot Pruning for Large Language Models](https://arxiv.org/html/2406.07831v1)

[原榜 New #126](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item126)，精确版 `2406.07831v1`。§§3.1–3.3、4.1–4.3/Fig.1。ALPS 用 operator splitting 求逐层稀疏约束，支持稳定后用预条件迭代重算该支持上的权重，避免把支持保留和重建求解当一个阶段。测量按 OPT/LLaMA、非结构与 N:M 分支；目标收敛和评测 PPL 不直接给整体部署速度。 仅报告。

### [Scaling Manipulation Learning with Visual Kinematic Chain Prediction](https://arxiv.org/html/2406.07837v1)

[原榜 New #131](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item131)，精确版 `2406.07837v1`。§§3–4/Figs.2–5 将机器人点位的视觉投影作为动作标签，跨机器人仍由自身逆映射和工作空间约束。用固定环境、相机和手臂对照实测与消融；不能由视觉一致性认证动作权限、碰撞防护或未验证机器人。 仅报告。

### [Small Scale Data-Free Knowledge Distillation](https://arxiv.org/html/2406.07876v1)

[原榜 New #155](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item155)，精确版 `2406.07876v1`。§§3.2–3.4、4/Figs.2–4/Tables 1–3 比较反演后的分布平衡与优先级采样。样本量、小模型和最终测试各自付费，不由数据合成结果称恢复训练集或获得真实分布权限。 仅报告。

### [An Empirical Study of Mamba-based Language Models](https://arxiv.org/html/2406.07887v1)

[原榜 New #163](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item163)，精确版 `2406.07887v1`。§§3.3–3.4/Tables 2–4/Figs. 2–3 和 §4/Tables 5–7/Fig. 5。Table 2 的 8B Mamba、Mamba-2、Transformer 都到 1.1T，Table 3 的 3.5T 只比较纯 Mamba-2 和 Transformer。五样例 MMLU、Phonebook 精复制及负载与下游平均分分别取证。§4 的混合在特定层比、顺序和数据下比较，单 token 最多 8 倍是预测图，不能当部署实测。作者 NVIDIA 条目显示 06-12 并指向同 arXiv，没有取得 06-12 可读独立发布原件，本日证六月十三原榜完整稿角色。 仅报告。

### [Grounding Multimodal Large Language Models in Actions](https://arxiv.org/html/2406.07904v1)

[原榜 New #170](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item170)，精确版 `2406.07904v1`。§§3.2–3.3、4.1–4.3 的七类 action adapter 在作者五环境受控对照，连续学编码与离散映射到已有语义 token 分别有效。仅解释模拟／受控机器人的指标与动作接口边界，无现实授权和部署保证。 仅报告。

### [FDLoRA: Personalized Federated Learning of Large Language Model via Dual LoRA Tuning](https://arxiv.org/html/2406.07925v1)

[原榜 New #182](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item182)，精确版 `2406.07925v1`。§§3.1–3.5、4 的本地/共享低秩分工和融合实验以受测设备及任务为限。模型、通信轮及共享更新的可见性各有边界，不因 LoRA 推隐私保证或低通信的普遍性。 仅报告。

### [Guiding In-Context Learning of LLMs through Quality Estimation for Machine Translation](https://arxiv.org/html/2406.07970v1)

[原榜 New #207](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item207)，精确版 `2406.07970v1`。§§3.1–3.5、4 对多语言翻译下按 quality estimate 选 ICL 的预算和无评分筛选基线。要计 oracle 重排序与生成预算，少数语言与可检验翻译人口不推任意任务。 仅报告。

### [Fewer Tokens and Fewer Videos: Extending Video Understanding Abilities in Large Vision-Language Models](https://arxiv.org/html/2406.08024v1)

[原榜 New #229](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item229)，精确版 `2406.08024v1`。§3.2.1/Eqs. 1–2、§4.4/Table 5/Fig. 3。通过帧上 query 的峰值 cross-attention 选择输出 token；同 S4-V 的 16–256 token 对照量入完整 FLOPs 与任务分数，Fig. 3 另测视频和图像数据混合比例及加入阶段。默认 128、10% 只适用作者场景，小指标有反退，不由效率点签任意训练人口替代。 仅报告。

### [Adaptively Bypassing Vision Transformer Blocks for Efficient Visual Tracking](https://arxiv.org/html/2406.08037v1)

[原榜 New #233](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item233)，精确版 `2406.08037v1`。§§3.2–3.4、4/Fig.2 以动态 bypass、固定剪枝以及稠密骨干在有限 tracking 数据对照。最差场景仍可用完整路径，单帧省算和实际成流延迟不同。 仅报告。

### [CFG++: Manifold-constrained Classifier Free Guidance for Diffusion Models](https://arxiv.org/html/2406.08070v1)

[原榜 New #246](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item246)，精确版 `2406.08070v1`。§§3.1–3.2、4.1–4.3/Figs.2–5，生成的干净估计走条件差，回到下一步噪声方向仍用无条件模型预测。比较同模型固定步数的生成、反演和编辑，不由示意曲面证明任意扩散都保低维流形。作者当前仓显示 06-12 日级上传，不独自取代 arXiv 当窗发布。 仅报告。

### [Flash-VStream: Memory-Based Real-Time Understanding for Long Video Streams](https://arxiv.org/html/2406.08085v1)

[原榜 New #254](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item254)，精确版 `2406.08085v1`。§§3.1–3.4、5.2–5.4/Figs.1–4。Flash-VStream 的时空/摘要/检索记忆与问答解码分别推进；在 VStream-QA 和普通离线视频 QA 下拆对照，训练与 cache 写读成本、视频长度、任意帧补查不能互相替代。 仅报告。

### [Supportiveness-based Knowledge Rewriting for Retrieval-augmented Language Modeling](https://arxiv.org/html/2406.08116v1)

[原榜 New #273](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item273)，精确版 `2406.08116v1`。§§2.2–2.3、4.1、4.3–4.5/Tables 1、3、5。以同一评估 LLM 的答案 perplexity 相对无检索和原片段比较，分别筛无效候选与较弱改写，再训练偏好。Llama2/Mistral 工作点独立看检索、压缩和回答表现；对给定答案的支持分不是事实适用性，短 token 也不证明端到端延迟。 仅报告。

### [Examining Post-Training Quantization for Mixture-of-Experts: A Benchmark](https://arxiv.org/html/2406.08155v1)

[原榜 New #284](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item284)，精确版 `2406.08155v1`。§§3.3、4.1–4.2、5/Tables 1–6 对 Mixtral 的块／专家／线性层级和相对位宽，辨别激活量化与仅权重量化。模型大小、校准和任务质量共变，为被测原模型证据；纸面 bits/FLOP 没有验实际内核等效。 仅报告。

### [ConMe: Rethinking Evaluation of Compositional Reasoning for Modern VLMs](https://arxiv.org/html/2406.08164v1)

[原榜 New #286](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item286)，精确版 `2406.08164v1`。§§3.1、4–5/Fig.2 用图像条件负样本及人核移出常见偏置，比较纯文本 PPL 与图文实际回答。难负样本定义、评委及测试集人口限制推论；不由 adversarial 字样转作真实攻击。 仅报告。

### [Diffusion-Promoted HDR Video Reconstruction](https://arxiv.org/html/2406.08204v1)

[原榜 New #303](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item303)，精确版 `2406.08204v1`。§§3.1–3.3、4/Figs.2–4 受控时序对齐、多输入 latent 扩散、重建图像度量。不能以补纹理质量证明未记录亮度或任意场景颜色一致。 仅报告。

### [DistilDoc: Knowledge Distillation for Visually-Rich Document Applications](https://arxiv.org/html/2406.08226v1)

[原榜 New #315](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item315)，精确版 `2406.08226v1`。§§3.1–3.5、4 比较不同视觉布局学生、蒸馏方式与传给 LLM 的结构化提示；骨干差、文档类别与目标转译成本都要单验。 仅报告。

### [The Importance of Positional Encoding Initialization in Transformers for Relational Reasoning](https://arxiv.org/html/2406.08272v1)

[原榜 New #335](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item335)，精确版 `2406.08272v1`。§§3.1–3.5/Figs.2–6 随机幅度、不同位置方案和拟合到潜在关系结构做对照。任务为受控合成、大小和初始化范围局部；相似 attention map 不能证明大型 Transformer 内部因果。 仅报告。

### [AdaNCA: Neural Cellular Automata As Adaptors For More Robust Vision Transformer](https://arxiv.org/html/2406.08298v1)

[原榜 New #345](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item345)，精确版 `2406.08298v1`。§§3.2–3.3、4 的 NCA adapter、插入层和干净类别/扰动的稳定性用不同观测读；只采用防御质量比较，不扩到部署攻击、规避或跨域保障。 仅报告。

### [Is Programming by Example solved by LLMs?](https://arxiv.org/html/2406.08316v1)

[原榜 New #352](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item352)，精确版 `2406.08316v1`。§§3–4/Figs.2–5 仅取安全合成程序归纳，从随分布参数变化的执行准确与错误分析诊断例子不足。不能从模板关系推出任意程序、通用证明或生产执行权限。 仅报告。

### [UDON: Universal Dynamic Online distillatioN for generic image representations](https://arxiv.org/html/2406.08332v1)

[原榜 New #358](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item358)，精确版 `2406.08332v1`。§§3.2、4.1–4.3/Tables 1–4 比较跨域师生和动态在线保持的训练安排。域采样、教师初始化以及蒸馏目标在局部人口中一同决定结果，不能把合并训练等同固定总 FLOP。 仅报告。

### [ProTrain: Efficient LLM Training via Memory-Aware Techniques](https://arxiv.org/html/2406.08334v1)

[原榜 New #360](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item360)，精确版 `2406.08334v1`。§§3.1–3.4、4.2.1–4.2.4、Fig.5、Appendix Fig.7。ProTrain 把持续驻留状态块和有界复用缓冲与按 block 的 checkpoint/swapping 放在同一采样模型上选取。测得和预测的峰在更大 batch 有差额，比较四卡 3090/A100、主机传输等待及容量失败；不从选出的配置泛推不同拓扑净收益。 整合 `TRAIN-ZERO` [Ch39 状态块 / 激活放置](../../../../books/part-04-training-system/39-zero.md#从-gpu-resident-shard-到-cpu-authoritative-layer-stream)。

### [Diff-A-Riff: Musical Accompaniment Co-creation via Latent Diffusion Models](https://arxiv.org/html/2406.08384v1)

[原榜 New #382](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item382)，精确版 `2406.08384v1`。§§3–4/Figs.1–3/Tables 1–2 用 latent 音频扩散对伴奏条件和提示，有界样例中计节奏与音频质量。普通音乐创作范围，不能验证声音身份、版权或任意素材的合法性。 仅报告。

### [Large Language Models Must Be Taught to Know What They Don't Know](https://arxiv.org/html/2406.08391v1)

[原榜 New #384](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item384)，精确版 `2406.08391v1`。§§3–5/Figs.2–5/Table 1 在良性问题上用可评分正误训练小头或 LoRA。区分 MC 与开题后的准确率、AUROC、ECE 等决策条件、grader 对答案错误识别；不能出任意领域安全认证。 仅报告。

### [VisionLLM v2: An End-to-End Generalist Multimodal Large Language Model for Hundreds of Vision-Language Tasks](https://arxiv.org/html/2406.08394v1)

[原榜 New #386](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item386)，精确版 `2406.08394v1`。§§3.1–3.3、4.1–4.3/Figs.2–4。Super Link 用具名中间 token 传条件给不同头；多阶段共享骨干训练及任务级 loss 需说明，任务总数不能推全类闭环、统一质量或运行速度。 仅报告。

### [Scaling Value Iteration Networks to 5000 Layers for Extreme Long-Term Planning](https://arxiv.org/html/2406.08404v1)

[原榜 New #389](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item389)，精确版 `2406.08404v1`。§§3.1–3.2、4.1–4.2 通过不同层深及 latent state 对照迷宫、虚拟导航。卷积值传播和深层优化依任务布局，结果不能证明开放世界规划最优或现实行动。 仅报告。

### [Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/html/2406.08414v1)

[原榜 New #394](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item394)，精确版 `2406.08414v1`。§§3–5/Figs.1–4/Tables 1–2，作者用 MT-Bench 中良性多轮对话作为搜索反馈，AlpacaEval 2.0、TL;DR、IMDb 另作留出验证。留出没有消除模型或批判者依赖，不能把一次候选发现承诺为任意高阶偏好、线上权限或无需复核。 仅报告。

### [Diffusion Soup: Model Merging for Text-to-Image Diffusion Models](https://arxiv.org/html/2406.08431v1)

[原榜 New #404](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item404)，精确版 `2406.08431v1`。§§3–5 的同初始建模、分片 weight soup 和作者图像评测，分开条件风格与目标数据的遗忘测量。作者分布近似受假设约束，不据移除一个权重自动宣布单样本完全删除或无额外成本。 仅报告。

### [TasTe: Teaching Large Language Models to Translate through Self-Reflection](https://arxiv.org/html/2406.08434v1)

[原榜 New #405](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item405)，精确版 `2406.08434v1`。§§3.1–3.3、4/Tables 1–4 比较同底座下多任务微调、生成质量及自修订。只在特定有限训练和语种中看修订是否改善，不能据翻译分跳到任意自纠或变换。 仅报告。

### [OLMES: A Standard for Language Model Evaluations](https://arxiv.org/html/2406.08446v1)

[原榜 New #411](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item411)，精确版 `2406.08446v1`。§§2–4/Fig. 1/Table 3。OLMo-1.7-7B 训练早期同数据的 cloze formulation 已见信号，而字母选项（MCF）近随机；跨 15 模型的比较任何单一 cloze normalization 都不通吃。按版本固定 prompts、few-shot 顺序、归一和答案解析；作者观测没有给跨训练、数据集或能力的唯一普适协议。 仅报告。

### [Magpie: Alignment Data Synthesis from Scratch by Prompting Aligned LLMs with Nothing](https://arxiv.org/html/2406.08464v1)

[原榜 New #420](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item420)，精确版 `2406.08464v1`。§§2–3.5、4/Tables 1–4 在作者对齐教师上生成普通指令再筛选，并跟不同规模样本与学生模型评测。筛选人口、评委和生成预算共同决定结果；不采取可能的敏感数据示例，不把合成当恢复私有训练集或任意安全性。 仅报告。

### [Scaling Laws in Linear Regression: Compute, Parameters, and Data](https://arxiv.org/html/2406.08466v1)

[原榜 New #422](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item422)，精确版 `2406.08466v1`。§§3–4.2、5/Figs.1–4，随机特征投影、Gaussian prior 和幂律 covariance 下按有效样本量控制阶数，比较 bias 与方差项。合成模拟验证仅在该模型，不能把条件结论转出深网、分布外或训练时数。 仅报告。

### [RMem: Restricted Memory Banks Improve Video Object Segmentation](https://arxiv.org/html/2406.08476v1)

[原榜 New #430](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item430)，精确版 `2406.08476v1`。§§3–5 的受控 memory deciphering、固定容量与旧更新方式对照，保留基准视频的相似物体、帧增量和长时失配。得分终点限分割，不推任意长期状态缓存。 仅报告。

### [Improving LLMs for Recommendation with Out-Of-Vocabulary Tokens](https://arxiv.org/html/2406.08477v1)

[原榜 New #431](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item431)，精确版 `2406.08477v1`。§§3.2–4.2、5 将用户/项目语义表示、词表外 token、图关系训练和推荐度量分开。推荐转化和训练标签稀疏性仍依条件，不扩大到通用模型记忆。 仅报告。

### [Real3D: Scaling Up Large Reconstruction Models with Real-World Images](https://arxiv.org/html/2406.08479v1)

[原榜 New #433](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item433)，精确版 `2406.08479v1`。§§4.1–4.2、5.1–5.2/Fig.2 比较合成强监督与真实单图的伪标签/一致损失，报告筛选、真实图像域和多视图指标。前后身份和遮挡不可见要保，不能声称完整真实三维。 仅报告。

### [Guiding Frame-Level CTC Alignments Using Self-knowledge Distillation](https://arxiv.org/html/2406.07909v1)

[原榜 Cross #461](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item461)，精确版 `2406.07909v1`。§§2–4 用学生阶段的 frame-level CTC 校正对照普通训练，检验不同训练口径的 WER 与对齐。跨投引用不构成第二事件；实测只覆盖原词表/音频人口。 仅报告。

### [One-Step Effective Diffusion Network for Real-World Image Super-Resolution](https://arxiv.org/html/2406.08177v1)

[原榜 Cross #478](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item478)，精确版 `2406.08177v1`。§§3–4 按低清输入的真实退化与评测对比单步生成及扩散基线，保输出大小和数据监督；不从公式兑现未知数据或端侧 wall-time。 仅报告。

### [Understanding Sounds, Missing the Questions: The Challenge of Object Hallucination in Large Audio-Language Models](https://arxiv.org/html/2406.08402v1)

[原榜 Cross #497](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item497)，精确版 `2406.08402v1`。§§2–4/Figs.1–3 把 sound cue 存在与答题涉及该对象的混淆单列，受作者音频-文本输入和注释控制。低层存在判断不替代问答所需的推理，不从良性原任务推安全表现。 仅报告。

### [Can Transformers Learn Optimal Filtering for Unknown Systems?](https://arxiv.org/html/2308.08536v3)

[原榜 Replacement #551](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item551)，精确版 `2308.08536v3`。v2 原 §III 写 A 元素从 [-1,1] 取值再按最大特征值缩放；v3 §III 改为 [0,1]，C 同 [0,1]，其余线性系统和对照图保留。作者置换说明这是描述与实际实现之间的更正；不能把非负稳定矩阵上的报告当任意符号、谱或噪声下的经验，也没有新的复跑证据。 [前版](https://arxiv.org/html/2308.08536v2)。 仅报告。

### [ML-Bench: Evaluating Large Language Models and Agents for Machine Learning Tasks on Repository-Level Code](https://arxiv.org/html/2311.09835v3)

[原榜 Replacement #573](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item573)，精确版 `2311.09835v3`。v2 已有 Agent 仓库任务、full 与 quarter denominator 和 Pass@K。v3 §§3–4/Tables 2–3 将 Python/bash 提交一个程序的 ML-LLM-Bench 和有限原仓/任务的 ML-Agent-Bench 明确拆表，后一表另列成功数、成功条件及平均每成功项费用。仅以正常机器学习工作流诊断，无开放目标或自主安全动作。 [前版](https://arxiv.org/html/2311.09835v2)。 仅报告。

### [tinyCLAP: Distilling Constrastive Language-Audio Pretrained Models](https://arxiv.org/html/2311.14517v2)

[原榜 Replacement #574](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item574)，精确版 `2311.14517v2`。v1 已做 PhiNet、共享投影与表示剪枝、三声学任务和 GFLOPs 图。v2 §4.1–4.2/Table 2 单列不同编码器和投影预算的绝对值，配同硬件目的与评价；具体 MAC/FLOP 度量和模型数据约束，不能由表预测实机延迟。 [前版](https://arxiv.org/html/2311.14517v1)。 仅报告。

### [MobileDiffusion: Instant Text-to-Image Generation on Mobile Devices](https://arxiv.org/html/2311.16567v2)

[原榜 Replacement #575](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item575)，精确版 `2311.16567v2`。v1 已有 MobileDiffusion 架构、UFOGen、原 MS-COCO 和 iPhone 15 Pro 测时。v2 §§5.2–5.3/Tables 3–5、App.Fig.8 新 HPS v2、人偏好代理及不同少步权重适配和重建损失设置对照。固定分辨率、端上框架与训练算力；不重记已有部署证据，也不将代理看作真实选择。 [前版](https://arxiv.org/html/2311.16567v1)。 仅报告。

### [Behind the Magic, MERLIM: Multi-modal Evaluation Benchmark for Large Image-Language Models](https://arxiv.org/html/2312.02219v2)

[原榜 Replacement #578](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item578)，精确版 `2312.02219v2`。v1 已有 img edit、描述之 precision/recall 与物体名。v2 §§4.3–5、Figs.3–5/Table 3 增实际计数误差及以预测框 IoU 抽查改图是否留有信息；检测阈值、数量和模型可能引入偏差。只采用防御核验的人口和质量边界，不转写攻击测试。 [前版](https://arxiv.org/html/2312.02219v1)。 仅报告。

### [Emergence of In-Context Reinforcement Learning from Noise Distillation](https://arxiv.org/html/2312.12275v3)

[原榜 Replacement #586](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item586)，精确版 `2312.12275v3`。v2 已有 ADε 噪声退火及不同退火速率曲线（Fig.7→v3 Fig.10）。v3 App.A–C/Figs.7–9 扩到有限合成环境的 expert distillation 与用 BC 提取策略替换 oracle 生成数据。策略提取和测试环境各有分布限制；只取正常模拟任务，不外推探索行为和真实主动权限。 [前版](https://arxiv.org/html/2312.12275v2)。 仅报告。

### [Get More with LESS: Synthesizing Recurrence with KV Cache Compression for Efficient LLM Inference](https://arxiv.org/html/2402.09398v2)

[原榜 Replacement #621](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item621)，精确版 `2402.09398v2`。v1 已有用有界 recurrent state 补 token 稀疏 KV；v2 §§4/Appendix Tables 7–8 增 5% 稀疏时不同策略的 WikiText 和 PG-19，以及 A100/64 batch/512+512 下分列状态路径实际耗时。合并误差、prompt/generation 长度和缓存驻留的总付费需要重验。 [前版](https://arxiv.org/html/2402.09398v1)。 仅报告。

### [Diffusion Model with Cross Attention as an Inductive Bias for Disentanglement](https://arxiv.org/html/2402.09712v2)

[原榜 Replacement #622](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item622)，精确版 `2402.09712v2`。v1 已有向量与标量表示、cross-attention 归因及 CNN 正则对照。v2 §§4.2/4.5、Appendix Tables 8/11–13 追加 Shape3D 重建、具体 CNN/Transformer encoder 拆列和训练复杂度。受设定场景、维度和轴标签约束，不能输出真实因果解耦承诺。 [前版](https://arxiv.org/html/2402.09712v1)。 仅报告。

### [Do Pre-Trained Language Models Detect and Understand Semantic Underspecification? Ask the DUST!](https://arxiv.org/html/2402.12486v2)

[原榜 Replacement #627](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item627)，精确版 `2402.12486v2`。v1 已有成对陈述、补齐信息与 PPL 方向及回归；v2 Table 4 新 MCQ，比较 GPT2/OPT/Llama2 选项与模型响应数量。提示、次序、自然语料的不可辨识性仍在，只检正常语义欠定任务。 [前版](https://arxiv.org/html/2402.12486v1)。 仅报告。

### [Long-Context Language Modeling with Parallel Context Encoding](https://arxiv.org/html/2402.16617v2)

[原榜 Replacement #632](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item632)，精确版 `2402.16617v2`。v1 已有并行 context encoding、各段位置与缓存对照，也已报 2K+All/NQA 上相近的 F1 差额；v2 Appendix Table 11 明列各量测人口的长短，另在 App.D/Fig.4 加被测训练长度两侧合成 Needle 热图。只限这些样本和位置组合，不能由合成检索推通用速率或能力。忽略段落上下游时保容量和完整模型比较。 [前版](https://arxiv.org/html/2402.16617v1)。 仅报告。

### [Unsupervised Information Refinement Training of Large Language Models for Retrieval-Augmented Generation](https://arxiv.org/html/2402.18150v2)

[原榜 Replacement #634](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item634)，精确版 `2402.18150v2`。v1 已有人口、噪声比/位置和无 RAG 的 MMLU（T11→T14）。v2 Appendix Tables 11–13 加 BM25 换检索者、has-ans/replace 等三场景的 masking 对照。表对同任务的控制有界，不证明漫游库、坏输入安全或正证充分。 [前版](https://arxiv.org/html/2402.18150v1)。 仅报告。

### [Taming Throughput-Latency Tradeoff in LLM Inference with Sarathi-Serve](https://arxiv.org/html/2403.02310v2)

[原榜 Replacement #637](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item637)，精确版 `2403.02310v2`。v1 已有 chunked-prefill、stall-free 的叙述和相同两请求分布的独立／组合消融。v2 §§5.3–5.4/Table 4 报 Yi-34B 两人口重新测量，openchat_sharegpt4 组合 P99 TBT 0.14s（旧 0.29s），同表 P50 TTFT 0.76s，高于 hybrid-only 0.53s；arXiv 摘要的组合指标保另一配置。两版本同属一个实现家族，不能移植到任意并行拓扑/SLO。 [前版](https://arxiv.org/html/2403.02310v1)。 仅报告。

### [Larimar: Large Language Models with Episodic Memory Control](https://arxiv.org/html/2403.11901v2)

[原榜 Replacement #648](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item648)，精确版 `2403.11901v2`。v1 已有局部编辑协议、重述和编辑范围检测；v2 Table 13 追加不同重述量/范围检测下的知识泛化对照。仅用良性事实测试，量测不保证全局知识移除或免死角。不转写原列攻击或规避方法。 [前版](https://arxiv.org/html/2403.11901v1)。 仅报告。

### [Language Models can Exploit Cross-Task In-context Learning for Data-Scarce Novel Tasks](https://arxiv.org/html/2405.10548v3)

[原榜 Replacement #691](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item691)，精确版 `2405.10548v3`。v2 已有跨任务、强制解码、随机标签、任务语义提示和层间相关；v3 §4/Table 9 加固定一条 source 示例的 LLaMA2-7B-Chat 对照，标签表仅便于解释。主要采用固定候选时诊断选择和监督信号，不借此保证任意新标签、语言或输出。 [前版](https://arxiv.org/html/2405.10548v2)。 仅报告。

### [Batch and match: black-box variational inference with a score-based divergence](https://arxiv.org/html/2402.14758v2)

[原榜 Replacement #797](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item797)，精确版 `2402.14758v2`。v1 已有交替 matching 变分框架；v2 §5.3/Figs.5.3–5.4 与 App.E.8 扩展对 ADVI、GSM 的对比、有限预算误差与 VAE ELBO 曲线。比较原目标对数密度可微、后验形状与 per-step cost，不扩到任意大型模型。 [前版](https://arxiv.org/html/2402.14758v1)。 仅报告。

### [Provably Robust Score-Based Diffusion Posterior Sampling for Plug-and-Play Image Reconstruction](https://arxiv.org/html/2403.17042v2)

[原榜 Replacement #802](https://web.archive.org/web/20240613015906id_/https://arxiv.org/list/cs/new#item802)，精确版 `2403.17042v2`。v1 已有 DPnP 两类 sampler 和有限相位恢复对照；v2 §§5.1–5.3/App Tables 2–5 加 ImageNet 256 与 FFHQ 的指标和 NFE。只作普通图像测量，采样资源、中间残差和输入未知的先验范围必须匹配，不据 FID/SSIM 认证真实恢复。 [前版](https://arxiv.org/html/2403.17042v1)。 仅报告。

### [Meta 训练集群维护](https://engineering.fb.com/2024/06/12/production-engineering/maintaining-large-scale-ai-capacity-meta/)

[06-12 18:53:24Z 同期回放](https://web.archive.org/web/20240612185324id_/https://engineering.fb.com/2024/06/12/production-engineering/maintaining-large-scale-ai-capacity-meta/)保留发布时间 18:05:11Z。Maintenance trains 在常规适用范围一次轮休一域，留其它域作为可预期产能；不同层级组件按已验证兼容版本错开，训练作业含 CUDA 用户栈仍保持一致。OpsPlanner 协调重叠范围，单列维护与故障缓冲的耗尽停点、异常升级隔离和分阶段恢复。文章只说明生产实践及作者运行范围，无原实现、定量配对 SLO 或所有群零中断证明。 整合 `PLATFORM-TRAINING-OPERATOR` [Ch60 Gang 准入 / 维护边界](../../../../books/part-06-ai-infrastructure/60-training-operator.md#gang-scheduling-是外部契约)。

### [Google Smart Paste](https://research.google/blog/smart-paste-for-context-aware-adjustments-to-pasted-code/)

[原作者声明](https://x.com/GoogleAI/status/1800995872387518609) Snowflake 是 06-12T20:57:31.519Z，[同窗原文](https://web.archive.org/web/20240612210439id_/https://research.google/blog/smart-paste-for-context-aware-adjustments-to-pasted-code/)为 21:04:39Z。作者用粘贴位点附近的历史编辑提取训练数据，这个近邻启发式限制至局部任务；留住无需编辑样本。从约 4 万内部工程师的使用中，48.4% 粘贴经阈值有建议，其中 33.6% 显示超过 500ms，42.5% 的显示建议被接纳，约占所有粘贴的 6.9%。原文报告不同交互窗口与延迟，显式接受不证明每项正确、安全或用户愿意把评审自动化。 仅报告。

### [OpenAI Python 1.34.0](https://github.com/openai/openai-python/releases/tag/v1.34.0)

原 wheel 最早上传 06-12T19:00:30.008880Z，[exact tag 差分](https://github.com/openai/openai-python/compare/v1.33.0...v1.34.0.diff)和同版 wheel 在 FileCitation 移除原 quote: str 声明，保 file_id 和父 annotation 字段。已依赖结构化 quote 的下游应处理缺字段，不能从类型层推服务端绝对不发送文本、彻底拒收 extra 或线上行为经过验证。 仅报告。

### [Meta Cookbook #562](https://github.com/meta-llama/llama-cookbook/pull/562)

GitHub PR 06-13T03:52:19Z 开放，14:16:12Z 合入。[实际 notebook diff](https://patch-diff.githubusercontent.com/raw/meta-llama/llama-cookbook/pull/562.patch)让 GPU0 总内存小于 16e9 字节时使用 1024，否则 2048，保 int8/FP16/LoRA 原路径。因 batching_strategy 仍用 packing，输入 token 边界变化与峰值显存需一起验；物理容量不等训练可用内存，Colab 链接和注释不验证 T4 训练稳定。前日 #558 的起步入口不重复评价。 仅报告。

### [GLM-4 Composite Demo #155 的 API 后端](https://github.com/zai-org/GLM-4/pull/155)

[公共事件原始小时](https://data.gharchive.org/2024-06-12-16.json.gz)记录 PullRequestEvent 39237719172 在 06-12T16:06:41Z，也就是北京时间 06-13T00:06:41，PR 00:06:40 初开。头 `293ca3b8…` 的[原 patch](https://github.com/zai-org/GLM-4/pull/155.patch)保留 HF/vLLM，`ALL_TOOLS` 路径另显式选择面向本地 mock-compatible 端点的 API 分支，观察消息映射 tool 角色、请求转换函数 schema，固定非流式且只消耗首个调用。它只改变调用兼容面，没证明 tool 多项或流式、远端权限、服务调用正确；与 #164 的 GLM4V 图文 Gradio 路径无重复。 仅报告。

## 5. 缺口与下一步

以下为本窗终态保留项和窗外交接。缺失的证据不用于正面证据、Books 或无遗漏断言，取得指定原件后只定点重开。

- Anthropic、Google、Meta FAIR、DeepSeek、Moonshot、Z.ai、Baidu、Seed 和 MiniMax 的完整同期日目录未复原。[来源旁卷](../_sources/daily-20240614/SOURCE_EVIDENCE.md)记录实际入口、证据层和具名日期。只有可核的同日原始正文、原生完整历史目录或对应公开工件才能定点重开。腾讯混元全源和同身份、此前明确停止的 Google OpenReview 继续按原停止条件处理。
- Anthropic Scaling Interpretability 的官方网页日期为 June 13；作者视频 06-13T16:06:20Z（北京时间 06-14），当窗同期文章原件未恢复。Depth Anything V2 在 Seed 目录标北京时间 06-13，但精确 arXiv v1 初提交 UTC 06-13 17:59:56Z，作者仓只标 06-14 的较完整发布；更早演示与该论文、权重资格分别看。后窗按实际回执处理。
- ChatGLM3 同代码对象在本窗的 fork 公共事件已确证，上游主线精确首时间未证。有主仓同 SHA 的公共事件才定点改变角色。GLM4V #164 已证公开示例，仍用既有模型；普通模型调用不意味复现任意可用端点。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- 核原榜首尾同一 SHA `f1d9390f3388…`、三栏 438/61/312，计 811 个唯一编号；将 OAI 468、DataCite 937 的各自身份与公告日期角色分开。72 个唯一候选均核版本与实际证据段，48 New、3 Cross、16 Replacement、5 工程，45 深入、27 标准。定点补读的 Mamba 8B 受控实验、FTFV 视频 token、SKR 改写与 OLMES 已由原作者按实际表图加回。GLM-4 #155 用 16Z 公开记录与精确差分核协议边界；#164 和 fork 角色分开。
- 未入选材料按来源、题型和理由抽检，具名含 N3/N12/N19/N119/N270/N277/N293/N332/N393/N401、R602/R619/R693/R698/R710/R715/R738/R747/R749/R753/R757/R762 及两个官方 PyPI wheel、前后 Qwen、Seed 和 Meta #563。只采用具备对照的实际变动；明确范围外条目不作逐篇复读。
- Ch60 与 Ch39 均经 /root 独立写前和实际写后复核。两处各新增一段，分别保相邻容量约束、原 offload 权威和缓冲生命周期。Ch60 写前 `30817e644aa754d053ba07a4be987cd4695356a3ccf3d612be50da9f5f7161c7`、写后 `323736aadb34da51abf80111a52b30f1ebea7091d2161310261feebaf74ddb38`，索引 `5b6c71462abe9cb538c49d22ed7355d3353406ec`。Ch39 写前 `7e13822e028678a97c005dca5ce3f5cb514ee7020bc382018e75a89cfc62b824`、写后 `633a56e18c65d4031ccfb53f3306db9fa612e8030806b59aabfbcd0acbe079fc`，索引 `a66abcaca2f3213850c6d233aa76e884ef3b91f2`。未暂存。
- V3 格式、证据配对、Markdown 本地链接、工作树和暂存区 whitespace 检查通过。
