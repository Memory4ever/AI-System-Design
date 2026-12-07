# Daily Research — 2024-05-03

**规范：** V3
**窗口：** 2024-05-02 ～ 2024-05-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:36:39+08:00

## 1. 结论

PPO 的逐样本截平仍允许共享表示把别的样本概率比推过界。两状态算例和受限 ALE/MuJoCo 比较表明，跨状态策略方差近零时平均熵尚可保持较高。已在 Ch32 现有 clipping 推理链补上诊断，并保留稀疏奖励下共享主干变差的反例。长窗口 ICL、Clover 和 GPTQ 量化的实证分别区分可读上下文与任务学习、草稿接受收益与验证正确性、任务得分和置信分布。

CS 原公告 542 个唯一 ID，299 New、35 Cross、208 Replacement，先按主题初筛。作者审阅 42 个家族，包括 32 个首次技术稿、8 个重要修订和 2 个工程公开事件，21 深入、21 标准，书稿整合 1 项、已有覆盖 5 项。缺口集中在个别机构可见历史，整日报独立复核已通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 原回放](https://web.archive.org/web/20240501151329id_/https://openai.com/research) 05-01→[05-08](https://web.archive.org/web/20240508055459id_/https://openai.com/research)；[RSS](https://openai.com/news/rss.xml) 原目录所夹 04-29、05-06；[SDK 1.25.1](https://pypi.org/project/openai/1.25.1/) 15:52:51Z 上传、[精确变更](https://github.com/openai/openai-python/compare/v1.25.0...v1.25.1) | 已检查 | 1.25.1 只变更内部 mock Prism 与版本，运行接口未变。RSS 后录日期仅用于定位。 |
| SRC-ANTHROPIC | [News 05-01 原回放](https://web.archive.org/web/20240501095149id_/https://www.anthropic.com/news) 与 [Team/iOS 原文](https://www.anthropic.com/news/team-plan-and-ios) 及实际 05-01 项；[API release notes](https://platform.claude.com/docs/en/release-notes/overview) 2024 段 05-10、05-30、06-20；[SDK 发布](https://pypi.org/pypi/anthropic/json) 当窗滤上传为空 | 已检查 | Team/iOS 原文明确归 05-01 BJT；News 近点早于本窗，对现查之外早历史不下无遗漏结论。 |
| SRC-GOOGLE-AI | [DeepMind Blog 第9页](https://deepmind.google/blog/page/9/) 覆盖 2024-01～09，05 月主题定点；[Google Research Publications](https://research.google/pubs/) 和官方 arXiv 身份交核；[Vertex changelog](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 04-18→05-14、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) 04-09→05-10 | 受阻 | Google Research 现刊目录查不到早日级记录，其他可见日期段已核；本日无具名待处理的已停 Google/OpenReview 身份。 |
| SRC-META-AI | [Meta Blog 04-29](https://web.archive.org/web/20240429144717id_/https://ai.meta.com/blog/)→[05-02 16:09Z](https://web.archive.org/web/20240502160933id_/https://ai.meta.com/blog/)→[05-04](https://web.archive.org/web/20240504121153id_/https://ai.meta.com/blog/)；[Llama3 main](https://github.com/meta-llama/llama3) 时段 0；[Recipes main](https://api.github.com/repositories/667297720/commits?sha=main&since=2024-05-01T16%3A00%3A00Z&until=2024-05-02T15%3A59%3A59Z&per_page=100) 12 对象、#433 merge 与 #482 public PR 可核 | 受阻 | #455 普通教程。工程角色已裁定，#482 后到 main merge 落另日，FAIR 历史日级发表段仍缺。 |
| SRC-QWEN | Blog [p7](https://qwenlm.github.io/page/7/) 04-25→05-11，[p8](https://qwenlm.github.io/page/8/) 04-16→01-25；[Qwen-VL master](https://api.github.com/repos/QwenLM/Qwen-VL/commits?sha=master&since=2024-05-01T16%3A00%3A00Z&until=2024-05-02T15%3A59%3A59Z&per_page=100) 与 [Qwen1.5 main](https://api.github.com/repositories/752925682/commits?sha=main&since=2024-05-01T16%3A00%3A00Z&until=2024-05-02T15%3A59%3A59Z&per_page=100) 均 0 | 已检查 | Qwen1.5-110B 与后续 May 模型两侧路由；旧 Qwen-VL 默认分支经项目元数据纠正为 master。 |
| SRC-DEEPSEEK | [官方 Updates](https://api-docs.deepseek.com/updates/) 与 [V2 报告](https://arxiv.org/abs/2405.04434v1)；[Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 和 [MoE](https://github.com/deepseek-ai/DeepSeek-MoE) main 当窗 0，终止于 HTTP200 空页 | 已检查 | V2 创建于 04-22 的 repo 对象无公开可见性证明，作者 05-06 发布及 arXiv 角色在窗外。 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) / [Changelog](https://platform.kimi.com/blog/posts/changelog) 当前可见 2024 线不足；[官方组织](https://github.com/MoonshotAI) 创建排序定位站点和 Cookbook，窗内 commit 路由被 rate limit | 受阻 | 历史目录不完整；确切的原作者归档、带日期正式发布或本窗官方公开事件才重开。 |
| SRC-TENCENT-HUNYUAN | 用户明令停止的整源，本次继承未访问 | 受阻 | 只待用户解除停止并且相应公开原件可读。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查现有论文，最早邻近 Wayback 是 2026；[ChatGLM3](https://github.com/THUDM/ChatGLM3) 与 [CogVideo](https://github.com/zai-org/CogVideo) 定点窗内 0；[GLM-4](https://github.com/zai-org/GLM-4) 现仓创建于 05-15；[Release notes](https://docs.z.ai/release-notes/new-released) 可见历史较晚 | 受阻 | 只支持实际 repo 分支和已见目录；旧研究日级记录缺失。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 2024 API page_token 0/20/40/60 各 19/18/10/0，技术博客 0/20 各 2/0，API 自报 52/31，实际正文列表只见 47/2；StoryDiffusion 目录归 05-02，作者早项目/后 arXiv 分开 | 受阻 | StoryDiffusion 两分支已在 05-01 BJT 原作者网页及原图有证明；本日目录外链无新增技证；缺失的目录部分另隔离。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 现列表，[文心官方历史 changelog](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024-04-18/19→05-16，[ERNIE 分支](https://github.com/PaddlePaddle/ERNIE) release/v1.5 日期查询 0；[RLHB v1](https://arxiv.org/abs/2405.00578v1) 官方榜 New #260 | 已检查 | 研究论文与 arXiv 同家族只计一次。 |
| SRC-XIAOMI-MIMO | [官方入口](https://mimo.xiaomi.com/)；[作者初代模型 v1](https://arxiv.org/abs/2505.07608v1) 2025-05-12 提交，MiMo 原仓 2025-04-26 创建 | 不适用 | 此登记研究源当时尚未推出。 |
| SRC-MINIMAX | [官方英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog) 与 [组织](https://github.com/MiniMax-AI)；双语早页 8/9/10 分别 6/5/0，英文底至 2025-02，中文至 2024-10；研究 repo 最早可见 2025-01 | 受阻 | 现 research/news 无法覆盖目标 2024-05 的已不可见历史。 |
| SRC-ARXIV | [Thu 2 May 原公告 #1–542](https://web.archive.org/web/20240502154844id_/https://arxiv.org/list/cs/new) 299 New / 35 Cross / 208 Replacement，另一同字节；[原件与筛选](../_sources/daily-20240503/SOURCE_EVIDENCE.md#arxiv-原公告与停止点) | 已检查 | 同期原榜覆盖 CS，stat.ML 定点按衔接，DataCite 和 OAI 只补身份。 |
| SRC-OPENREVIEW | 只定点区分初稿/会议角色，目前有可独立核的 arXiv 原榜/精确版；[ICLR 2024 DeepMind 汇总](https://deepmind.google/blog/google-deepmind-at-iclr-2024/) 定位会议角色 | 未触发 | 继承已停止身份，本窗无理由请求该入口。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Llama Recipes #433](https://github.com/meta-llama/llama-cookbook/pull/433) | 2024-05-02 | Llama Recipes 主分支增加两条互斥的训练测量路径与测量窗口，2+2+2=6 | 标准完成 | 仅报告 |
| [Meta Llama Recipes #482](https://github.com/meta-llama/llama-cookbook/pull/482) | 2024-05-02 | 在公开的训练配置候选分支中将不受支持的 PEFT 模式转成显式入口拒绝，2+2+1=5 | 深入完成 | 仅报告 |
| [Queuing dynamics of asynchronous Federated Learning](https://arxiv.org/abs/2405.00017v1) | 2024-05-02 | 异步聚合按客户端队列与速度暴露快客户端采样偏差，2+2+2=6 | 标准完成 | 仅报告 |
| [SIMPLOT: Enhancing Chart Question Answering by Distilling Essentials](https://arxiv.org/abs/2405.00021v1) | 2024-05-02 | SIMPLOT 先以简化图表学表格，再将原图映入该表示，2+2+2=6 | 标准完成 | 仅报告 |
| [Towards a Search Engine for Machines: Unified Ranking for Multiple Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2405.00175v1) | 2024-05-02 | uRAG 共享排序器由多个 reader 的任务反馈优化，分开验证新 reader 与新任务，2+2+2=6 | 标准完成 | 仅报告 |
| [In-Context Learning with Long-Context Models: An In-Depth Exploration](https://arxiv.org/abs/2405.00200v1) | 2024-05-02 | 长上下文 ICL 将多样例读出与样例互相编码分离，3+2+2=7 | 深入完成 | 仅报告 |
| [SPAFIT: Stratified Progressive Adaptation Fine-tuning for Pre-trained Large Language Models](https://arxiv.org/abs/2405.00201v1) | 2024-05-02 | 分层比较部分可训练 LoRA、bias 与冻结层的组合，2+2+1=5 | 标准完成 | 仅报告 |
| [General Purpose Verification for Chain of Thought Prompting](https://arxiv.org/abs/2405.00204v1) | 2024-05-02 | 同一批 CoT 用步骤相关性、算术与逻辑的独立读数重排，2+2+2=6 | 标准完成 | 仅报告 |
| [Constrained Decoding for Secure Code Generation](https://arxiv.org/abs/2405.00218v1) | 2024-05-02 | 代码防守评估把正确且安全的联合通过率从只测安全的分母中分出，2+2+3=7 | 深入完成 | 仅报告 |
| [SemantiCodec: An Ultra Low Bitrate Semantic Audio Codec for General Sound](https://arxiv.org/abs/2405.00233v1) | 2024-05-02 | SemantiCodec 分开离散语义与声学细节，以 latent diffusion 重建，3+2+2=7 | 深入完成 | 仅报告 |
| [Semantically Consistent Video Inpainting with Conditional Diffusion Models](https://arxiv.org/abs/2405.00251v1) | 2024-05-02 | 同一补洞预测器比较独立、时序条件与长视频的采样策略，2+2+2=6 | 标准完成 | 仅报告 |
| [CodeHalu: Code Hallucinations in LLMs Driven by Execution-based Verification](https://arxiv.org/abs/2405.00253v1) | 2024-05-02 | 执行验证把普通生成代码的命名、环境资源与逻辑错误分开，2+2+2=6 | 标准完成 | 仅报告 |
| [Principled RLHF from Heterogeneous Feedback via Personalization and Preference Aggregation](https://arxiv.org/abs/2405.00254v1) | 2024-05-02 | 先决定反馈异质性来自个人表示、离散簇或群体汇总，再定学习对象，3+2+2=7 | 深入完成 | 仅报告 |
| [Clover: Regressive Lightweight Speculative Decoding with Sequential Knowledge](https://arxiv.org/abs/2405.00263v1) | 2024-05-02 | Clover 草稿位置沿先前猜测传递信息，并验证这份开销何时值回，3+3+2=8 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [对应章节](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标) |
| [LITO: Learnable Intervention for Truthfulness Optimization](https://arxiv.org/abs/2405.00301v1) | 2024-05-02 | LITO 在多档固定干预采样后，根据可答性和置信选回复，2+2+2=6 | 标准完成 | 仅报告 |
| [Streamlining Image Editing with Layered Diffusion Brushes](https://arxiv.org/abs/2405.00313v1) | 2024-05-02 | 将旧版多掩码的采样控制变成可单层保留、隐藏或删除的可回溯编辑，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [A Careful Examination of Large Language Model Performance on Grade School Arithmetic](https://arxiv.org/abs/2405.00332v1) | 2024-05-02 | GSM1k 难度匹配后的模型家族分差，是污染诊断线索而非标签，2+3+2=7 | 深入完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [对应章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Practical Dataset Distillation Based on Deep Support Vectors](https://arxiv.org/abs/2405.00348v1) | 2024-05-02 | 数据蒸馏区分靠近判别面的原样本与合成数据多样性，2+2+2=6 | 标准完成 | 仅报告 |
| [AdaMoLE: Fine-Tuning Large Language Models with Adaptive Mixture of Low-Rank Adaptation Experts](https://arxiv.org/abs/2405.00361v1) | 2024-05-02 | AdaMoLE 通过输入依赖的阈值及去阈重配权决定 LoRA 专家个数，3+2+2=7 | 深入完成 | 仅报告 |
| [Self-Refine Instruction-Tuning for Aligning Reasoning in Language Models](https://arxiv.org/abs/2405.00402v1) | 2024-05-02 | 用独立 self-refinement 阶段检验小模型自身候选与一次 teacher SFT，2+2+2=6 | 标准完成 | 仅报告 |
| [Monte Carlo Tree Search Boosts Reasoning via Iterative Preference Learning](https://arxiv.org/abs/2405.00451v1) | 2024-05-02 | 搜索把最终可验结果与中间模型自评分并入步骤级配对，3+2+2=7 | 深入完成 | 已有覆盖 `AGENT-PLANNING` [对应章节](../../../../books/part-07-agent/79-planning.md#候选未来与真实状态的边界) |
| [Harnessing the Power of Multiple Minds: Lessons Learned from LLM Routing](https://arxiv.org/abs/2405.00467v1) | 2024-05-02 | 路由器即使有强模型池也可能输于固定选模型，2+2+2=6 | 标准完成 | 仅报告 |
| [Is Temperature the Creativity Parameter of Large Language Models?](https://arxiv.org/abs/2405.00492v1) | 2024-05-02 | 同一模型同一故事提示下，温度对新颖、连贯及评价的影响分离，2+1+2=5 | 标准完成 | 仅报告 |
| [Navigating WebAI: Training Agents to Complete Web Tasks with Large Language Models and Reinforcement Learning](https://arxiv.org/abs/2405.00516v1) | 2024-05-02 | 离线示范初始化与小型模拟交互 RL 各承担一份训练数据，2+2+1=5 | 标准完成 | 仅报告 |
| [Mixture of insighTful Experts (MoTE): The Synergy of Thought Chains and Expert Mixtures in Self-Alignment](https://arxiv.org/abs/2405.00557v1) | 2024-05-02 | 自生成对齐链将步骤职责拆给专门 LoRA，并受限跳过部分步骤，2+2+2=6 | 标准完成 | 仅报告 |
| [The Real, the Better: Aligning Large Language Models with Online Human Behaviors](https://arxiv.org/abs/2405.00578v1) | 2024-05-02 | 以实际交互行为作反馈时，将行为拟合、偏好和人评作为不同量，2+3+2=7 | 深入完成 | 仅报告 |
| [Causal Evaluation of Language Models](https://arxiv.org/abs/2405.00622v1) | 2024-05-02 | CaLM 分离因果任务、呈现方式、prompt 策略与准确/稳健性，2+2+2=6 | 标准完成 | 仅报告 |
| ["I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust](https://arxiv.org/abs/2405.00623v1) | 2024-05-02 | 同答案的口头不确定措辞会改变人类依赖，应与模型置信单测，2+2+2=6 | 标准完成 | 仅报告 |
| [When Quantization Affects Confidence of Large Language Models?](https://arxiv.org/abs/2405.00632v1) | 2024-05-02 | 相近任务准确率可以伴随 4-bit GPTQ 概率校准与错误置信漂移，2+2+3=7 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [对应章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [Gradient-based Automatic Per-Weight Mixed Precision Quantization for Neural Networks On-Chip](https://arxiv.org/abs/2405.00645v1) | 2024-05-02 | 每权重位宽随资源代理联合学习，核拟合损失和实际合成资源，2+2+2=6 | 标准完成 | 仅报告 |
| [RST-LoRA: A Discourse-Aware Low-Rank Adaptation for Long Document Abstractive Summarization](https://arxiv.org/abs/2405.00657v1) | 2024-05-02 | 低秩长文摘要区分显式 discourse 关系类型和 parser 置信，2+2+1=5 | 标准完成 | 仅报告 |
| [No Representation, No Trust: Connecting Representation, Collapse, and Trust Issues in PPO](https://arxiv.org/abs/2405.00662v1) | 2024-05-02 | PPO-Clip 的概率尾部与表示秩退化可在共享参数下共同失效，3+3+3=9 | 深入完成 | 整合 `TRAIN-PPO` [对应章节](../../../../books/part-04-training-system/32-ppo.md#两个-clipping-小例子) |
| [Is Bigger Edit Batch Size Always Better? -- An Empirical Study on Model Editing with Llama-3](https://arxiv.org/abs/2405.00664v1) | 2024-05-02 | 同一编辑目标数下，MEMIT/EMMET 的分批次序和邻域损失另测，2+2+2=6 | 标准完成 | 仅报告 |
| [RGB$\leftrightarrow$X: Image decomposition and synthesis using material- and lighting-aware diffusion models](https://arxiv.org/abs/2405.00666v1) | 2024-05-02 | 共享物理语义通道的正向合成、反向分解分训练及对照，2+2+2=6 | 标准完成 | 仅报告 |
| [Self-Play Preference Optimization for Language Model Alignment](https://arxiv.org/abs/2405.00675v1) | 2024-05-02 | SPPO 用对当前策略的非传递成对胜率约束各回答的相对位移，3+3+2=8 | 深入完成 | 已有覆盖 `TRAIN-RLHF` [对应章节](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性) |
| [LISA: Reasoning Segmentation via Large Language Model](https://arxiv.org/abs/2308.00692v3) | 2024-05-02 | LISA 追加视觉骨干替换和冻结/训练的比较，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Retroformer: Retrospective Large Language Agents with Policy Gradient Optimization](https://arxiv.org/abs/2308.02151v2) | 2024-05-02 | Retroformer 增加 ALFWorld/WebShop 与回顾器弱迁移反例，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Response: Emergent analogical reasoning in large language models](https://arxiv.org/abs/2308.16118v2) | 2024-05-02 | GPT-3 类比反例增加同任务的人群对照及反事实理解检查，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PuzzleVQA: Diagnosing Multimodal Reasoning Challenges of Language Models with Abstract Visual Patterns](https://arxiv.org/abs/2403.13315v2) | 2024-05-02 | PuzzleVQA 把开源模型与人类参照放入原视觉规则侧测，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CCA 拟合代理及投影器去除对照](https://arxiv.org/html/2310.01012v4) | 2024-05-02 | CCA v4 增加代理相关性与投影器去除诊断，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AM-RADIO 追加同协议几何探针](https://arxiv.org/html/2312.06709v5) | 2024-05-02 | AM-RADIO v5 新增固定探针对照深度、法线及多视图，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [逆序关系的数据组织补随机分段](https://arxiv.org/html/2403.13799v2) | 2024-05-02 | 逆序数据 v2 增加保留段内次序的随机长度分段，重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Meta Llama Recipes #433](https://github.com/meta-llama/llama-cookbook/pull/433)

I433。#433 早期草稿于 04-15 已 public，2024-05-01T21:02:56Z 合并主分支对应目标日。与父提交比较，train_utils 的 profile 分支对短 trace 设等待、预热和 active cadence，另一分支在预热后计受支持算子的模型 FLOP/s。两者同时开报错，训练步数不足也报错。dispatch 覆盖范围和实际计时影响指标，不等硬件利用率。 [合入版代码](https://github.com/meta-llama/llama-cookbook/blob/0ab53c269ddf4c20d09705a12dfe39e92b687082/src/llama_recipes/utils/train_utils.py)。

仅报告，静态代码和主分支维护者证据，实机性能未验。

### [Meta Llama Recipes #482](https://github.com/meta-llama/llama-cookbook/pull/482)

I482。原 PR created_at 为 2024-05-02T04:07:47Z，GH Archive 原小时的 public open 04:07:49Z（event 38009936175，head 7ca0b66578…），其祖先 091d58df… 将 PrefixTuning 与 FSDP 下的 LLaMA-Adapter 前置拒绝，去除相关特殊包装模块，另加配置测试。04:18:34Z 同日公开分支更新（event 38010095245，head 4b93dc6080…）用 RuntimeError 代替这几类断言；LoRA 路径未改。此时只证候选分支接口和静态检查。主分支 merge 的 05-06T21:21:27Z 是 05-07 BJT，另日处理。 [精确 patch](https://github.com/meta-llama/llama-cookbook/pull/482.patch)、[公开小时原件](https://data.gharchive.org/2024-05-02-4.json.gz)、[当天末版配置](https://raw.githubusercontent.com/meta-llama/llama-cookbook/4b93dc60801fef5cf3009929463db9499d40a0de/src/llama_recipes/utils/config_utils.py)。

仅报告，原 recipes 的兼容检查分支和错用反馈都可定位到文件，未证明底层 PEFT/FSDP 的普遍能力，也无实机训练结果。

### [Queuing dynamics of asynchronous Federated Learning](https://arxiv.org/abs/2405.00017v1)

N13。§2–4、Table 1、Figs5–7。模型把客户端访问视为闭合排队网络，目标客户端权重与到达过程产生的接收比例分开，Generalized AsyncSGD 在非凸界中显式代入等待。固定并发、服务分布假设和 CIFAR/TinyImageNet 验证限定结果。 [精确正文](https://arxiv.org/html/2405.00017v1)。

仅报告，异质联邦与闭合排队假设下的示例，没有直接改写 GPU 同步训练路径。

### [SIMPLOT: Enhancing Chart Question Answering by Distilling Essentials](https://arxiv.org/abs/2405.00021v1)

N15。§2.1–2.3、Fig2、§3.2/Tables2–3。先学只保留必要数据表达的图，再对齐原图编码，最后交不改参数的问答步骤。表格 RDF1 和回答分别验，ChartQA 上读数不能覆盖原图视觉信息丢失。 [精确正文](https://arxiv.org/html/2405.00021v1)。

仅报告，保持 Ch23 的视觉证据和派生表示职责分离，具体 ChartQA 范围不足以固化配方。

### [Towards a Search Engine for Machines: Unified Ranking for Multiple Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2405.00175v1)

N62。原文 §§2–4、Tables 2–7。集中 reranker 消费不同下游系统对检索结果的任务评分，比较只按同数据集训练的基线以及未见模型/数据/任务三个迁移层。KILT 及初始检索候选池既定，缺失文档无法由重排补出。 [精确正文](https://arxiv.org/html/2405.00175v1)。

仅报告，任务条件化排序及来源接口已有一般 owner，单语料实验支持候选配置而非共享排序器部署准则。

### [In-Context Learning with Long-Context Models: An In-Depth Exploration](https://arxiv.org/abs/2405.00200v1)

N74。§§2.2、3–4、Tables 1–2/Figs2–6。受限解码给同一任务标签集，对比用随机/检索样例、微调和相同样例不同序。随机换序的变动会随样例增加下降，按标签排序在长序更差。允许 query 看全体样例、限制样例间 attention 的分块能保相当表现，极短分块仍失分，支持该设置中 query 读出承载一部分收益，不能推广到自由生成或因果断言。 [精确正文](https://arxiv.org/html/2405.00200v1)。

仅报告，所测长窗分类和受限标签解码限定该对照，实际摄入、读出注意和任务表现仍是三份验收。

### [SPAFIT: Stratified Progressive Adaptation Fine-tuning for Pre-trained Large Language Models](https://arxiv.org/abs/2405.00201v1)

N75。§3.2、§4/Tables1–2、§7。SPAFIT 按 Transformer 深度组合 adapter/bias/冻结，BERT 的 GLUE 数组含单纯 LoRA、BitFit 和全量微调，对比训练参数与精度；单一骨干的层级选择不说明 LoRA rank/深度的多模型准则。 [精确正文](https://arxiv.org/html/2405.00201v1)。

仅报告，受测小模型的 PEFT 层选择消融。

### [General Purpose Verification for Chain of Thought Prompting](https://arxiv.org/abs/2405.00204v1)

N77。§3.2–3.5、§4/T1、Figs3–4。对比随机链和低困惑度，以及同一批候选的单链选择和 self-consistency；早段分数不自证后段有效，判定者的数学校验与开放逻辑评分强度不同。 [精确正文](https://arxiv.org/html/2405.00204v1)。

仅报告，所测合成推理链与额外判读成本限定了结果。

### [Constrained Decoding for Secure Code Generation](https://arxiv.org/abs/2405.00218v1)

N83。仅取防守证据。§3、§5 Tables2–4：CodeGuard+ 同测功能与安全，secure-pass@k 要求同一个样本同时通过两套检查，secure@kpass 在固定可通过人口上衡量。StarCoder2 的整体条件和约束频率较高子集结果不同。有限检查覆盖无上线保证。 [精确正文](https://arxiv.org/html/2405.00218v1)。

仅报告，Ch72 的可信边界与 Ch66 的指标分母有现论点，本次限安全评价，没有复述攻击、复现或操作细节。

### [SemantiCodec: An Ultra Low Bitrate Semantic Audio Codec for General Sound](https://arxiv.org/abs/2405.00233v1)

N91。§III-A–E、§IV、主听音/下游任务表。冻结语义编码后聚类得语义 token，第二声学编码器和量化器补充语义码未表示的细节，按作者口径区别标准 residual VQ，解码器以两离散流作条件恢复音频。低码率和音质、语义识别须各验，作者英语/声音/音乐条件无端到端交互时延或任意语种保证。 [精确正文](https://arxiv.org/html/2405.00233v1)。

仅报告，双码本语义到渲染问题由 Ch23 管，本次只保作者固定码率和重建器样例。

### [Semantically Consistent Video Inpainting with Conditional Diffusion Models](https://arxiv.org/abs/2405.00251v1)

N100。§4.1–4.5、§5.3/T1、§5.5/T2–3、附录 T4–5。利用遮罩与已知像素条件，长视频对所选不完整帧以可见像素为条件，比较分组及条件采样；对照不同扩散求解与输出历史时序的采样设置，分场景与遮罩条件汇报。测试内的时序/图像指标不能推无边界物体连续性。 [精确正文](https://arxiv.org/html/2405.00251v1)。

仅报告，具体输入遮罩工况与采样器，非通用视频生成结论。

### [CodeHalu: Code Hallucinations in LLMs Driven by Execution-based Verification](https://arxiv.org/abs/2405.00253v1)

N101。§§3–5、Fig2/Tables1–2。常规良性代码题用验证、识别、构建三步形成四类样本，对模型失败切片；现有执行与测试覆盖才有辨别力，通过测试不能认证其余行为。 [精确正文](https://arxiv.org/html/2405.00253v1)。

仅报告，仅保良性代码评测的条件性，执行结果不构成上线权限或安全保证。

### [Principled RLHF from Heterogeneous Feedback via Personalization and Preference Aggregation](https://arxiv.org/abs/2405.00254v1)

N102。§§3–5、Figs1、3；§3 共享特征与个人向量，§4 假设潜在分簇并按簇估计，§5 的比较反馈和概率意见有不同描述及可识别前提。结论随覆盖、共享表示或簇可分性和真实反馈假设改变，不能把聚合唯一化或实验当全人群。 [精确正文](https://arxiv.org/html/2405.00254v1)。

仅报告，Ch31 的人群差异与多目标聚合是正式接口，本次有限目标与假设留作理论证据。

### [Clover: Regressive Lightweight Speculative Decoding with Sequential Knowledge](https://arxiv.org/abs/2405.00263v1)

N107。§3.1–3.4、§4.1–4.3/Fig7/Tab1。相对独立 Medusa heads，回归连接把先前已取样的候选送下一 head，attention decoder 再从因果可见缓存读前缀，预处理 augmenting block 是另一改动。消融后段 top-k 下降；两 Baichuan 尺寸、多批大小上作者分别报每步多提交 token 与吞吐。目标的正确验证规则及分布守恒不能由该性能表代替。 [精确正文](https://arxiv.org/html/2405.00263v1)。

已有覆盖，Ch48 对草稿树、候选依赖和验证权限分别定义，保留此有限历史对照。 [`INFER-SPECULATIVE-DECODING`](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标)

### [LITO: Learnable Intervention for Truthfulness Optimization](https://arxiv.org/abs/2405.00301v1)

N124。§§2.2–4.2、§6/Fig3/Table1。用离散固定强度各生成候选，用回复的隐藏状态训练正确性分类器。推理时从预测正确的回复取模型置信最高的一个，否则表达不确定。与固定强度和未干预比较，需另付全生成与筛选成本；输出判别与外部事实核验分开。 [精确正文](https://arxiv.org/html/2405.00301v1)。

仅报告，按首版 TruthfulQA 等固定问答保留原作者 trade-off，不引入行为授权。

### [Streamlining Image Editing with Layered Diffusion Brushes](https://arxiv.org/abs/2405.00313v1)

[N131 原榜](https://web.archive.org/web/20240502154844id_/https://arxiv.org/list/cs/new#item131)。2023 [Diffusion Brush v1](https://arxiv.org/html/2306.00219v1) 与同年 [v2](https://arxiv.org/html/2306.00219v2) 都可用多掩码、不同种子或扩散节点控制局部重采样。2024 [精确 v1](https://arxiv.org/html/2405.00313v1) §§3.1–3.2/Algorithms 1–2/Fig2 缓存回放所需的起点及混合 latent，逐层记录遮罩、种子、提示和适用步段。§5 对照旧原型不能单独移除已用的掩码，当前可隐藏或删除单层。重叠区域应分别核验层顺序和非局部去噪，原件未证明重排结果相同或像素严格局部。§3.4、§4/Figs7、11–12 与 §5 的作者小样本艺术家研究和 MagicBrush 示例只支持有限交互预算。

仅报告。Ch24 已按受控状态、采样和层消费条件处理局部编辑，本项保留可回放 UI 的具体早期实验与统计限制。

### [A Careful Examination of Large Language Model Performance on Grade School Arithmetic](https://arxiv.org/abs/2405.00332v1)

N143。§3.1–3.2 人工题目质量与人工/模型难度控制，§4–5/Fig1 同评测协议比较 GSM8k 与新题，部分家族差异明显、部分近零。旧题逐字符似然和性能差给相关但不能查明各厂家训练集或排除别的题目偏差。 [精确正文](https://arxiv.org/html/2405.00332v1)。

已有覆盖，Ch66 将污染证据、跨分布差额和固定对照分开。 [`PLATFORM-EVALUATION-SYSTEM`](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布)

### [Practical Dataset Distillation Based on Deep Support Vectors](https://arxiv.org/abs/2405.00348v1)

N151。§3.1–3.2/§4/T1。用深层近边界支持样本，在同每类预算对比混入高信息样本与独用蒸馏表。实测是指定图像分类训练器，离边界近不等同所有新架构的样本价值。 [精确正文](https://arxiv.org/html/2405.00348v1)。

仅报告，固定数据习得预算的局部对照。

### [AdaMoLE: Fine-Tuning Large Language Models with Adaptive Mixture of Low-Rank Adaptation Experts](https://arxiv.org/abs/2405.00361v1)

N160。§3.2 Eqs4–7，§4–5/Tables1–3/Figs2–3。p≥τ 后以 p−τ 归一，分母要有正质量，1/N 下的阈值上界与放宽后的实验范围需分列。比较 LoRA、固定 top-k 与阈值，实际激活数受层/矩阵/输入影响；Llama2-7B 小任务未验证跨设备派发、驻留或实际端到端节省。 [精确正文](https://arxiv.org/html/2405.00361v1)。

仅报告，Ch21 与 Ch30 已定义 route／adapter 边界，本实验没有共同算力或生产路由量测。

### [Self-Refine Instruction-Tuning for Aligning Reasoning in Language Models](https://arxiv.org/abs/2405.00402v1)

N180。§2.1–2.2、§3.2/§4.1–4.4/Table1、Figs2–3。先蒸馏老师示范，再从学生采样自筛后做细化，分同任务/外域及资源较少的版本；额外生成和筛选预算增加，不能把不同预算读成完整同计算因果。 [精确正文](https://arxiv.org/html/2405.00402v1)。

仅报告，具体教师/学生与算术、常识任务群。

### [Monte Carlo Tree Search Boosts Reasoning via Iterative Preference Learning](https://arxiv.org/abs/2405.00451v1)

N202。§2.1–2.2、§3、§4/Tables1–2/Fig2。树搜索利用可验证终点和步骤模型价值构造 DPO 的同前缀分支；两信号的可信层不同，迭代数据与固定收集另比。Arithmo、ARC-C 和 Mistral-7B 等验证不足以隔离全部搜索额外开销，数学用可核答案和常识另验。 [精确正文](https://arxiv.org/html/2405.00451v1)。

已有覆盖，Ch79 的验证、搜索与提交层分账延续，原作者规模和额外预算保留。 [`AGENT-PLANNING`](../../../../books/part-07-agent/79-planning.md#候选未来与真实状态的边界)

### [Harnessing the Power of Multiple Minds: Lessons Learned from LLM Routing](https://arxiv.org/abs/2405.00467v1)

N211。§2.1–2.2、§4/Table3、App Fig3。用 maj@10 标模型是否会答建立 oracle 与训练标签，之后以选择器在线只调用一个模型。GSM8K/MMLU 中实际 classifier 的部分成效低于单模型，容量、数据量和 oracle 子集不可互换。 [精确正文](https://arxiv.org/html/2405.00467v1)。

仅报告，局部反例支持分别核强模型、可路由覆盖和 oracle 支持，未给通用成本优势。

### [Is Temperature the Creativity Parameter of Large Language Models?](https://arxiv.org/abs/2405.00492v1)

N223。方法、Figs1–2、Tables1–2。固定 Llama2 和单一叙事条件改变采样温度，结合人评与文本统计；不同评价项的移动方向和评分可靠度有差别，未给所有任务的创造力刻度。 [精确正文](https://arxiv.org/html/2405.00492v1)。

仅报告，Ch20 的随机性与任务质量不是同量，本例限单提示、人评。

### [Navigating WebAI: Training Agents to Complete Web Tasks with Large Language Models and Reinforcement Learning](https://arxiv.org/abs/2405.00516v1)

N230。作者 Training Method、实验 Table1–2。先示范学习再在 MiniWoB 任务以 V-MPO 补反馈，对比只拟合和复合方法，资源口径和受测任务都有限。仅普通隔离模拟界面，不支持实际网站操作可靠性。 [精确正文](https://arxiv.org/html/2405.00516v1)。

仅报告，良性小任务的局部学习配方，非开放浏览代理执行。

### [Mixture of insighTful Experts (MoTE): The Synergy of Thought Chains and Expert Mixtures in Self-Alignment](https://arxiv.org/abs/2405.00557v1)

N249。§3.1–3.3/Figs2–3，§4.2–4.3/Tables1–3。比较原本回答、结构化 AlignCoT、专家和跳步变体，代价含额外阶段及权重。自动比较目标与实际行为变化不同。 [精确正文](https://arxiv.org/html/2405.00557v1)。

仅报告，限定在原作者良性帮助性、步骤合成和动态预算，未作为通用可靠性设计。

### [The Real, the Better: Aligning Large Language Models with Online Human Behaviors](https://arxiv.org/abs/2405.00578v1)

N260。§§3–5、§6.1–6.4/Figs3–6。把 query/answer/反馈联合交判别器，生成策略消费行为分数，再和常规 RLHF、混合训练在百度搜索作者环境比较。采样曝露和互动习惯仍可能混入反馈，人评只支撑其题池，不能从点击/后续动作反推满意、同意或因果。 [精确正文](https://arxiv.org/html/2405.00578v1)。

仅报告，Ch31 已对齐 value 代理与最终任务目标，此处私有日志与非随机性限定采用。

### [Causal Evaluation of Language Models](https://arxiv.org/abs/2405.00622v1)

N276。§§3–6，Overview Figs1.5–1.6 及模型规模/场景的错误分析，在同定义内区分关联、干预、反事实目标，并且对不同改写策略与错误类型分层。有限合成题和版本配置上，尺度关系不单调，任务分数无法认证真实世界干预推断。 [精确正文](https://arxiv.org/html/2405.00622v1)。

仅报告，Ch66 因果任务定义、分母与参照仍须跟各题设绑定。

### ["I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust](https://arxiv.org/abs/2405.00623v1)

N277。作者方法与 Tables1–2，N=404 预注册在线实验，固定模拟搜索接口改变第一/第三人称不确定或无提示，比较依赖和准确。只采人机实验，不涉及医学回答内容；措辞是 UI 干预，结果不能推出模型概率校准或通用行为。 [精确正文](https://arxiv.org/html/2405.00623v1)。

仅报告，具体招募、问题和措辞条件保留。

### [When Quantization Affects Confidence of Large Language Models?](https://arxiv.org/abs/2405.00632v1)

N283。§3.1–3.2、§4–5/Tables1–2/Figs1–2。同模型压缩前后，分别看准确、ECE、真标签概率、按原置信分桶和 Jensen–Shannon 距离。BLOOM/OPT 某些桶影响不同，LLaMA 不遵循作者其他模型族尺度趋势。所测六个选择题不等生成概率或任何其他量化方案。 [精确正文](https://arxiv.org/html/2405.00632v1)。

已有覆盖，Ch49/Ch66 的精度与校准分别验收；保留实际模型/算法家族证据。 [`INFER-TENSORRT-LLM`](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移)

### [Gradient-based Automatic Per-Weight Mixed Precision Quantization for Neural Networks On-Chip](https://arxiv.org/abs/2405.00645v1)

N286。§III-C–D、§IV–V 与 FPGA 表格。用 surrogate gradient 更新连续位宽代理，舍入定点，计计算资源代理与最终合成分开。全展开 FPGA 实例可改变精度粒度，不能以训练代理证明通用 GPU kernel 或部署效能。 [精确正文](https://arxiv.org/html/2405.00645v1)。

仅报告，该硬件形状和用途不改量化通用路径。

### [RST-LoRA: A Discourse-Aware Low-Rank Adaptation for Long Document Abstractive Summarization](https://arxiv.org/abs/2405.00657v1)

N290。§4.2/Fig3、§5/Tables2–4。分别注入类型和不确定性，随机遮住一部分解析结构作消融；只支持作者摘要指标和模型，不能用 F1 或自动评价替代事实性。 [精确正文](https://arxiv.org/html/2405.00657v1)。

仅报告，解析结构任务依赖强。

### [No Representation, No Trust: Connecting Representation, Collapse, and Trust Issues in PPO](https://arxiv.org/abs/2405.00662v1)

N292。§§3.1–3.2.1/Figs1–5、§4/Fig6/Eq2。两状态模型显示不同状态表示趋同后，未截平样本继续改另一样本已截平的 ratio。作者训练中高平均熵可伴随零跨状态差异，部分 ALE/MuJoCo 反例及正则对照区分 feature rank、ratio tail、塑性和回报。PFO 约束旧/新同状态预激活，Gravitar 稀疏回报共享主干更差。 [精确正文](https://arxiv.org/html/2405.00662v1)。

整合，Ch32 特定 diagnostics 接回共享参数局部目标，只有一段。 [`TRAIN-PPO`](../../../../books/part-04-training-system/32-ppo.md#两个-clipping-小例子)

### [Is Bigger Edit Batch Size Always Better? -- An Empirical Study on Model Editing with Llama-3](https://arxiv.org/abs/2405.00664v1)

N293。§§2.1–2.2、3.1–3.3/Figs1–5/附录设定。Llama3-8B 上常规模型编辑比较一批、顺序与混合，最大 4096 编辑；局部邻域指标先受损，EMMET 个别量尺的方向与 MEMIT 不同。单层和有限事实集合不知所有层与任务的最好批次。 [精确正文](https://arxiv.org/html/2405.00664v1)。

仅报告，Ch5 已含编辑的保留与泛化验收，限定模型和 edit 样本。

### [RGB$\leftrightarrow$X: Image decomposition and synthesis using material- and lighting-aware diffusion models](https://arxiv.org/abs/2405.00666v1)

N295。作者 Image Decomposition/Synthesis Methods、Tables1–2。RGB→X 输出材料多通道，X→RGB 条件生成另训，材质/灯光和模型先验交缠，逆向多解。真实/合成室内场景数据与指标不同，不能用重渲染视觉一致认证真实材质或场景物理。 [精确正文](https://arxiv.org/html/2405.00666v1)。

仅报告，有限图像基准，Ch25 不升级为世界交互证据。

### [Self-Play Preference Optimization for Language Model Alignment](https://arxiv.org/abs/2405.00675v1)

N298。§4.1–4.2/Alg1/Eq4.7–4.11、§5/Tables1–2/Figs1–2。有条件 oracle 的理论聚合和作者实际每 prompt 多个生成、PairRM 及高低挑选分开；比较 DPO/IPO 只约束对内差而 SPPO 以各自胜率减 1/2 为目标。有限轮 MT-Bench 初轮回退，第 3 轮改善，协议依赖评委和额外采样。 [精确正文](https://arxiv.org/html/2405.00675v1)。

已有覆盖，Ch31 的成环偏好与移动锚点保留原博弈与内层估计分工，具体 SPPO 实例仍是有条件报告证据。 [`TRAIN-RLHF`](../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)

### [LISA: Reasoning Segmentation via Large Language Model](https://arxiv.org/abs/2308.00692v3)

R388。v2 与 v3 同有 <SEG> 读出，v3 §5.4/Table3 将 Mask2Former 与 SAM、SAM LoRA、ReasonSeg 微调的组合放到同表。结果的差异依赖既有预训练权重和少样本集，不能孤立归为仅 mask decoder 或只提高 LoRA。 [精确正文](https://arxiv.org/html/2308.00692v3)。

仅报告，增加同接口实验对照，依 Ch23 的多模态任务分工判定。

### [Retroformer: Retrospective Large Language Agents with Policy Gradient Optimization](https://arxiv.org/abs/2308.02151v2)

R389。两版仅支持良性模拟。v1 §4 已有冻结 action-agent/可训练回顾器，实验以 HotPotQA 为主；v2 §5.2–5.3/Table2/Fig6 扩到固定重试预算下的 ALFWorld 与 WebShop 受测环境，后者改善较小，不能由语言回顾替代任务探索。 [精确正文](https://arxiv.org/html/2308.02151v2)。

仅报告，回顾仍只提供下轮上下文，新增环境对比限定。

### [Response: Emergent analogical reasoning in large language models](https://arxiv.org/abs/2308.16118v2)

R397。v1 已有合成字母表和增大间隔的操纵，v2 §7.1 Figs2、4、6 增加可配人类任务参照，并在 Fig5 加反事实理解检查。保持既有操纵和本次新增结果的边界。不能从 GPT-3 单设置推所有语言模型，亦不能单凭合成任务判一般类比能力。 [精确正文](https://arxiv.org/html/2308.16118v2)。

仅报告，实际新增独立诊断，Ch66 参照对应的变换对照。

### [PuzzleVQA: Diagnosing Multimodal Reasoning Challenges of Language Models with Abstract Visual Patterns](https://arxiv.org/abs/2403.13315v2)

R480。v1 已有从感知到规则提示分解，v2 §§4.2/5、Tables1–2/Figs4–5 新增 Qwen-VL-Chat 等开源基线与 human/model 分别比较。真实原因不能仅凭题内给真值后提升断定，模型人口不同不当作版本提升。 [精确正文](https://arxiv.org/html/2403.13315v2)。

仅报告，只保报表覆盖变化和共同题设。

### [CCA 拟合代理及投影器去除对照](https://arxiv.org/html/2310.01012v4)

[原榜 Replacement #407](https://web.archive.org/web/20240502154844id_/https://arxiv.org/list/cs/new#item407)，[前一精确版](https://arxiv.org/html/2310.01012v3)。v3 已有 CCA/SSL 分析。v4 附录 H.2/Fig9 新报 SSL-EY CCA 代理相关性，H.1、H.3 与新增 Table2 核投影器：1000-epoch 作者 CIFAR-100 top1，去掉投影器由 67.52 降至 65.21，所测 Barlow Twins 为 71.38。固定数据及作者训练条件只支持实际读出差异，不能由较好训练代理直接给下游准入。

仅报告。保留论文新增的局部对照与可复核条件。

### [AM-RADIO 追加同协议几何探针](https://arxiv.org/html/2312.06709v5)

[原榜 Replacement #432](https://web.archive.org/web/20240502154844id_/https://arxiv.org/list/cs/new#item432)，[前一精确版](https://arxiv.org/html/2312.06709v4)。v4 已有多教师视觉学习主体。v5 §5.5/Table9 才给 NAVI 对照。同一固定 probe 下 RADIO ViT-H/16 的深度、法线和多视图分别是 81.0、58.5、62.1，DINOv2-g/14-reg 是 83.2、59.6、59.9。只支持该分层几何读出有不同取舍。全三项不混成统一能力，也不证 3D 训练和世界模型。

仅报告。保留论文新增的局部对照与可复核条件。

### [逆序关系的数据组织补随机分段](https://arxiv.org/html/2403.13799v2)

[原榜 Replacement #481](https://web.archive.org/web/20240502154844id_/https://arxiv.org/list/cs/new#item481)，[前一精确版](https://arxiv.org/html/2403.13799v1)。v1 已有逆序目标和词/实体保持。v2 §§2、3.2–3.5、Tables4、6、7 及 App B/C 加随机长度 token 段、跨段逆排且各段内部不变。固定人物关系和选项时有全名的条件表现提高，部分仅日期或姓氏关系几乎不改善，分段上限短于必要描述时收益弱。不能把局部关联读成普适的逻辑逆向推理。

仅报告。保留论文新增的局部对照与可复核条件。

## 5. 缺口与下一步

本窗终态保留项均不用于正面候选、Books 或完整覆盖断言。原件后来可得时只定点重开。

- [Google Research](https://research.google/pubs/)、[Meta FAIR](https://ai.meta.com/research/)和 [Z.ai](https://www.zhipuai.cn/zh/research) 不能补回原年月的日级研究目录。Seed 论文列表实际 47/自报 52、博客 2/自报 31，剩余需要可读同期原条目及正式日期。各已取得材料按实际角色处理。
- [Moonshot/Kimi](https://platform.kimi.com/blog) 与 [MiniMax](https://www.minimaxi.com/blog) 的现有可见记录缺早期目标位置。需要原作者相应目标日期的公开目录或具名一方来源。
- 腾讯混元整源及同身份按用户原停止执行，本轮未访问。只在用户解除对应停止且原件可读后定点重开。

窗外交接：StoryDiffusion 05-01 BJT 同一架构两分支已可证，后到 arXiv 和作者正文由相应日报比较新增对照。当前工作树与 index 未见本日旧稿，Git 历史查询遇本地缺失树，历史状况未核尽。

## 6. 复核

复核者：/root/week_acceptance（整日报独立复核），/root（首批准入与 Ch32 写前及写后复核）。

结论：通过

本次独立核对了归属北京时间 05-02 的三栏原榜、窗侧旧页、14 个固定来源和已触发的实际范围，复核 42 个 §3 与 §4 配对、8 个家族修订和 2 个工程公开事件。复核恢复了 #482 的当窗公开分支与 #483 的独立合入归属，收窄 R397、LITO、SemantiCodec、视频 inpainting 的声明，复比 CCA、AM-RADIO、关系逆序和 Layered Diffusion Brushes 的相邻原版。撤回、语义改判和安全信号按原文范围处理。对其他排除分层核对 17 个样本，包括方法无增量/普通工具、领域、旧同核的 N1、N39、N52、N79、N193、N197、N238、N254、N297 和 C304，以及安全/修订边界的 N118、N157、N174、N210、R353、R415、R531。范围外宽榜没有通读全文。

核对 Ch32 实际落盘与作者写前快照，只增加 PPO 共享表示段及来源标记，两侧 clip/KL 论点、Git 索引 e17ed3aedbc1 及作用域符合独立前后复核。V3、报告及来源附录的本地链接和标题锚点、工作树与暂存区和新文件空白均通过。外部目录与用户停止保留于 §5，当前无剩余可执行工作。
