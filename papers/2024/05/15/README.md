# Daily Research — 2024-05-15

**规范：** V3
**窗口：** 2024-05-14 ～ 2024-05-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:08:58+08:00

## 1. 结论

GPT-4o 的同期作者证据区分共享多模态网络、作者音频延迟对照和首日真正可调用的输入/输出边界。OpenAI Python 1.30.0 在客户端状态类型和轮询路径纳入 incomplete，结束等待与任务成功分别判定。Gemini Python 0.5.3 的真实 wheel 把计数请求、模式编码和文件传输参数分开。训练与推理解耦候选包括统一序列并行、批内推测进度、参数局部恢复和分词自动机构造。

Tuesday 计算机原榜 1,149 个不重复 ID，634 New、107 Cross、408 Replacement。按主题初筛，本次作者逐项审阅 61 项，46 个 New 首版、3 个 Cross 首版、7 个重要修订与 5 个当前可证工程家族。22 项深入，39 项标准。13 条正常仓库日期请求重置后已恢复。整日报独立复核通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [05-14 原新闻](https://web.archive.org/web/20240514074709id_/https://openai.com/news/) 和 [首份技术原文](https://web.archive.org/web/20240513173656id_/https://openai.com/index/hello-gpt-4o/)、[公开实录](https://www.youtube.com/watch?v=DQacCB9tDaw)、本窗 SDK 与 tokenizer 工件 | 已检查 | 现 RSS 时间与原技术对象和现场时钟不一致，采用已证本窗角色。模态与 API 实际支持须分开。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [05-14 原 News](https://web.archive.org/web/20240514182057id_/https://www.anthropic.com/news)，[Claude 欧洲](https://www.anthropic.com/news/claude-europe) 原发布 07:00Z，Python 上传记录 | 已检查 | 地区交付范围，未见此文新模型、训练或客户端机制。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4–5](https://deepmind.google/research/publications/page/4/) 的 05-08→05-28、[DeepMind Blog p9](https://deepmind.google/blog/page/9/) 与 [Google Research 2024 目录](https://research.google/pubs/?category=2024)，[Gemini](https://ai.google.dev/gemini-api/docs/changelog#05-14-24)／[Vertex 变更](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_14_2024)，[Python 0.5.3](https://pypi.org/project/google-generativeai/0.5.3/) 当窗工件 | 受阻 | Research 年筛缺日级顺序。I/O 现场技术、Gemini／Vertex 日期级上线和已证 SDK 工件分属各自角色，原证不覆盖全部研究目录。 |
| SRC-META-AI | [05-16 原 Blog](https://web.archive.org/web/20240516053653id_/https://ai.meta.com/blog/) 可见 05-02/07/08；[工程当月](https://engineering.fb.com/2024/05/) 与 Llama3/Recipes 目标主线实际 2/16 条 | 已检查 | 列出已有家族合入、下载路径与文档变动。未从这些局部修改推出模型或权重变动。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/) 05-11 前段与后续模型，p8 向前；Qwen1.5／VL 当窗两主线返回 1/0 条 | 已检查 | Qwen1.5 对 SFT／导出命令说明有调整，保实际文档范围与所调外部工具版本。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 与 [API 更新](https://api-docs.deepseek.com/updates/)，V2/Coder/MoE 当窗主线均 0 | 受阻 | 历史 API 现档早界 05-17，缺目标窗正式 API 目录。可见主线范围已经关闭。 |
| SRC-MOONSHOT | [Platform](https://platform.kimi.com/blog) 与 [04-30→05-29 发布日志](https://platform.kimi.com/blog/posts/changelog)，Cookbook/作者网站主线分别 0/0 条 | 已检查 | 只覆盖已列产品与两条仓库主线，未取得可纳的本日变化。 |
| SRC-TENCENT-HUNYUAN | 继承用户整源停止，本窗无访问 | 受阻 | 需解除原范围或提供获授权原件。 |
| SRC-ZAI | [正式研究目录](https://www.zhipuai.cn/zh/research) 与[发布说明](https://docs.z.ai/release-notes/new-released)，ChatGLM3/CogVideo/GLM-4 三主线返回 1/0/0 条 | 受阻 | 保 #1212 的实际合入角色。历史 Research 需要本日可读原目录或同渠道具名原件。 |
| SRC-BYTEDANCE-SEED | [技术目录](https://seed.bytedance.com/en/public_papers) 固定 2024 语种和页，实际论文 19/18/10/0，博客 2/0，可见 47/52、2/31，Git decoupleQ 当窗 1 条并验证公开推送 | 受阻 | 仓库中的受测对照已有原件，官网缺自报余量的同期原目录。 |
| SRC-BAIDU-ERNIE | [官方 2024-05 发布说明](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 与 [Python SDK Chat](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/xlmokikxe)，[Qianfan 分发](https://pypi.org/pypi/qianfan/json)，ERNIE release/v1.5 当窗 0 条 | 已检查 | 以可见历史日志核文档，现 Chat 细节页空响应，不从空页扩展字段取值、包与运行结论。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/) 和 [初代 v1](https://arxiv.org/abs/2505.07608v1) 到 2025-05 才出现 | 不适用 | 登记模型研究项目晚于当期。 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog) 和 [英文](https://www.minimax.io/blog) 第 8–10 页实见 6/5/0，底 2024-10/2025-02，Agent 技术入口更晚，现最早公开仓对象到 2025-01 | 受阻 | 缺 2024-05 原目录。 |
| SRC-ARXIV | [窗口内 Tuesday CS 原榜](https://web.archive.org/web/20240514155145id_/https://arxiv.org/list/cs/new)、多份同字节原件、分科与具体版本，见[原件](../_sources/daily-20240515/SOURCE_EVIDENCE.md#arxiv-原榜及公告日) | 已检查 | 仅按约定主题处理，OAI/DOI 补 ID 不等版本公告。 |
| SRC-MLSYS | [2024 官方日程](https://mlsys.org/Conferences/2024/Schedule) 05-13 09:00 PDT 至 05-14 09:00 PDT 前，[2024 论文集](https://proceedings.mlsys.org/paper_files/paper/2024) 定点 | 已检查 | 本窗早侧为演讲、教学和海报日，05-14 09:00 PDT 论文场已出窗。日程不替代论文发布日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-4o 初次公开技术报告](https://web.archive.org/web/20240513173656id_/https://openai.com/index/hello-gpt-4o/) | 2024-05-14 | GPT-4o 把文本、视觉和音频交给同一端到端模型，首日接口按输入与输出限制，3+3+3=9 | 深入完成 | 已有覆盖 `INFER-REQUEST-LIFECYCLE` [对应章节](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#pipeline-fusion减少-handoff也收紧-failure-domain) |
| [OpenAI Python 1.30.0](https://pypi.org/project/openai/1.30.0/) | 2024-05-14 | Assistants poll helper 遇 incomplete 返回 Run，区分停止轮询与模型任务完成，2+2+2=6 | 深入完成 | 仅报告 |
| [Gemini Python 0.5.3](https://pypi.org/project/google-generativeai/0.5.3/) | 2024-05-14 | Gemini Python 0.5.3 把生成请求预算、结构化模式和上传策略显式化，2+3+2=7 | 深入完成 | 仅报告 |
| [文心千帆 Python SDK 当日文档变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 2024-05-14 | 千帆 Python SDK Chat 新文档把置信输出、结束原因及工具信息作为响应字段，2+2+1=5 | 深入完成 | 仅报告 |
| [decoupleQ 发布增补的 Task B 对照](https://github.com/ByteDance-Seed/decoupleQ/commit/8b8754a4051accb1153ece5b925e2ba37d26e9e6) | 2024-05-14 | decoupleQ 加入冻结整数量化参数后按有标签 ASR 数据适配的独立任务对照，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [On-the-fly Learning to Transfer Motion Style with Diffusion Models: A Semantic Guidance Approach](https://arxiv.org/abs/2405.06646v1) | 2024-05-14 | 在受控人体动画中把未配对风格条件变成测试时窄适配，2+2+2=6 | 标准完成 | 仅报告 |
| [Large Language Models as Planning Domain Generators](https://arxiv.org/abs/2405.06650v1) | 2024-05-14 | 普通规划域生成用可求解性之后的语义动作差分定界，2+2+2=6 | 标准完成 | 仅报告 |
| [ATG: Benchmarking Automated Theorem Generation for Generative Language Models](https://arxiv.org/abs/2405.06677v1) | 2024-05-14 | 自动提出定理需要把数学声明、证明脚本和新增性分开量，2+2+2=6 | 标准完成 | 仅报告 |
| [Exploring the Compositional Deficiency of Large Language Models in Mathematical Reasoning](https://arxiv.org/abs/2405.06680v1) | 2024-05-14 | 数学组合脆弱性用同题概念与陷阱条件拆开，2+2+2=6 | 标准完成 | 仅报告 |
| [Fleet of Agents: Coordinated Problem Solving with Large Language Models using Genetic Particle Filtering](https://arxiv.org/abs/2405.06691v1) | 2024-05-14 | 粒子群多模型调用用状态选择和群体候选维持不同路径，2+2+2=6 | 标准完成 | 仅报告 |
| [LLMs can Find Mathematical Reasoning Mistakes by Pedagogical Chain-of-Thought](https://arxiv.org/abs/2405.06705v1) | 2024-05-14 | 分步发现推理错误需要校验模型判断与错误所在位置，2+2+2=6 | 标准完成 | 仅报告 |
| [Hypothesis Testing Prompting Improves Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2405.06707v1) | 2024-05-14 | 在固定符号推理题先假设结论再回查事实前提，2+2+2=6 | 标准完成 | 仅报告 |
| [Shared Virtual Memory: Its Design and Performance Implications for Diverse Applications](https://arxiv.org/abs/2405.06811v1) | 2024-05-14 | 在所测 AMD SVM 路径中，页缺失会触发整段迁移，超额分配会放大热点换入换出，3+2+2=7 | 深入完成 | 仅报告 |
| [Aladdin: Joint Placement and Scaling for SLO-Aware LLM Serving](https://arxiv.org/abs/2405.06856v1) | 2024-05-14 | 将长度预测误差、请求放置与单模型服务的 TP worker 配置一起纳入 SLO 预算，3+3+2=8 | 深入完成 | 已有覆盖 `INFER-SCHEDULING` [对应章节](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling) |
| [Non-confusing Generation of Customized Concepts in Diffusion Models](https://arxiv.org/abs/2405.06914v1) | 2024-05-14 | 少样本多概念定制需保同图内两个概念和通用参照，2+2+2=6 | 标准完成 | 仅报告 |
| [TAI++: Text as Image for Multi-Label Image Classification by Co-Learning Transferable Prompt](https://arxiv.org/abs/2405.06926v1) | 2024-05-14 | 多标签视觉 prompt 将从文字构造的代理输入与跨任务迁移分别验证，2+2+2=6 | 标准完成 | 仅报告 |
| [Identifying Key Terms in Prompts for Relevance Evaluation with GPT Models](https://arxiv.org/abs/2405.06931v1) | 2024-05-14 | 检索相关性评审要限制提示用词改变的是指标还是评分者，2+2+2=6 | 标准完成 | 仅报告 |
| [Training-free Subject-Enhanced Attention Guidance for Compositional Text-to-image Generation](https://arxiv.org/abs/2405.06948v1) | 2024-05-14 | 多主体生成把各自视觉条件和采样时局部引导拆开，2+2+2=6 | 标准完成 | 仅报告 |
| [Retrieval Enhanced Zero-Shot Video Captioning](https://arxiv.org/abs/2405.07046v1) | 2024-05-14 | 零样本视频描述把视频—文字相似检索与最终生成分离，2+2+2=6 | 标准完成 | 仅报告 |
| [CoViews: Adaptive Augmentation Using Cooperative Views for Enhanced Contrastive Learning](https://arxiv.org/abs/2405.07116v1) | 2024-05-14 | 对比学习增强用可学习策略选择配对视图并约束奖励，2+2+2=6 | 标准完成 | 仅报告 |
| [Combining multiple post-training techniques to achieve most efficient quantized LLMs](https://arxiv.org/abs/2405.07135v1) | 2024-05-14 | SmoothQuant 与 GPTQ 的组合要同时核重构阶梯、缩放轴和定点工件，2+3+2=7 | 深入完成 | 仅报告 |
| [Learning Reward for Robot Skills Using Large Language Models via Self-Alignment](https://arxiv.org/abs/2405.07162v1) | 2024-05-14 | 普通机器人任务的写奖励与从实际仿真反馈修奖励分层，2+2+2=6 | 标准完成 | 仅报告 |
| [Enhanced Online Test-time Adaptation with Feature-Weight Cosine Alignment](https://arxiv.org/abs/2405.07171v1) | 2024-05-14 | 在线适配用特征与分类权重相似度校正熵的置信失配，2+2+2=6 | 标准完成 | 仅报告 |
| [Differentiable Model Scaling using Differentiable Topk](https://arxiv.org/abs/2405.07194v1) | 2024-05-14 | 用相对排名和可学软阈值在资源代理下选择模型宽深，2+2+2=6 | 标准完成 | 仅报告 |
| [Building a Strong Pre-Training Baseline for Universal 3D Large-Scale Perception](https://arxiv.org/abs/2405.07201v1) | 2024-05-14 | 3D 预训练在帧级多模态对齐之外保持同场景语义，2+2+2=6 | 标准完成 | 仅报告 |
| [Unified Video-Language Pre-training with Synchronized Audio](https://arxiv.org/abs/2405.07202v1) | 2024-05-14 | 视频文字预训练用同步声流补局部 patch 与全局对应监督，2+2+2=6 | 标准完成 | 仅报告 |
| [Ensemble Successor Representations for Task Generalization in Offline-to-Online Reinforcement Learning](https://arxiv.org/abs/2405.07223v1) | 2024-05-14 | 离线到在线强化学习把可复用动态事实与新任务奖励分开，2+2+2=6 | 标准完成 | 仅报告 |
| [Learnable Tokenizer for LLM-based Generative Recommendation](https://arxiv.org/abs/2405.07314v1) | 2024-05-14 | 可学习推荐 token 同时约束语义、协同信号和码使用偏斜，2+2+2=6 | 标准完成 | 仅报告 |
| [Can Language Models Explain Their Own Classification Behavior?](https://arxiv.org/abs/2405.07436v1) | 2024-05-14 | 语言模型自述的分类解释按具体行为分布独立验，2+2+2=6 | 标准完成 | 仅报告 |
| [MCS-SQL: Leveraging Multiple Prompts and Multiple-Choice Selection For Text-to-SQL Generation](https://arxiv.org/abs/2405.07467v1) | 2024-05-14 | 同一个查询的 SQL 提议和多选选择分配不同推理预算，2+2+2=6 | 标准完成 | 仅报告 |
| [Strategic Data Ordering: Enhancing Large Language Model Performance through Curriculum Learning](https://arxiv.org/abs/2405.07490v1) | 2024-05-14 | 指令微调课程须区分难度定义、数据集和模型基线，2+2+2=6 | 标准完成 | 仅报告 |
| [OpenBot-Fleet: A System for Collective Learning with Real Robots](https://arxiv.org/abs/2405.07515v1) | 2024-05-14 | 普通移动机器人群采集与训练发布用固定可追溯接口，2+2+2=6 | 标准完成 | 仅报告 |
| [SambaNova SN40L: Scaling the AI Memory Wall with Dataflow and Composition of Experts](https://arxiv.org/abs/2405.07518v1) | 2024-05-14 | SN40L 把选定整模型专家的驻留和流式计算分配给三级存储，3+3+2=8 | 深入完成 | 仅报告 |
| [EMS-SD: Efficient Multi-sample Speculative Decoding for Accelerating Large Language Models](https://arxiv.org/abs/2405.07542v1) | 2024-05-14 | 批内各请求接受长度不同，用压紧输入和每样本进度替代最短接受对齐，3+2+2=7 | 深入完成 | 仅报告 |
| [MuMath-Code: Combining Tool-Use Large Language Models with Multi-perspective Data Augmentation for Mathematical Reasoning](https://arxiv.org/abs/2405.07551v1) | 2024-05-14 | 数学代码-推理混合的训练收益需分预先数学阶段和工具轨迹筛选，2+2+2=6 | 标准完成 | 仅报告 |
| [Hyperparameter Importance Analysis for Multi-Objective AutoML](https://arxiv.org/abs/2405.07640v1) | 2024-05-14 | 多指标超参的重要性随使用人权重和 Pareto 范围变化，2+2+2=6 | 标准完成 | 仅报告 |
| [Constructing a BPE Tokenization DFA](https://arxiv.org/abs/2405.07671v1) | 2024-05-14 | 固定规范 BPE 字典时把字符语言的 DFA 编译为 canonical token 读取器，3+2+3=8 | 深入完成 | 整合 `MODEL-TOKENIZER` [对应章节](../../../../books/part-02-model/11-tokenizer.md#从无状态预处理到会话级增量接口) |
| [Establishing a Unified Evaluation Framework for Human Motion Generation: A Comparative Analysis of Metrics](https://arxiv.org/abs/2405.07680v1) | 2024-05-14 | 人体动画的时序对齐多样性和外观/覆盖指标各自可退，2+2+2=6 | 标准完成 | 仅报告 |
| [A Unified Sequence Parallelism Approach for Long Context Generative AI](https://arxiv.org/abs/2405.07719v1) | 2024-05-14 | 正交 Ulysses–Ring process group 拆开 head 重排与长序列遍历，3+3+2=8 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束) |
| [Synthetic Test Collections for Retrieval Evaluation](https://arxiv.org/abs/2405.07767v1) | 2024-05-14 | 合成检索测试把造查询、造相关性和系统排序一致性分开，2+2+2=6 | 标准完成 | 仅报告 |
| [DEPTH: Discourse Education through Pre-Training Hierarchically](https://arxiv.org/abs/2405.07788v1) | 2024-05-14 | 预训练中让句子边界承担独立的篇章顺序目标，2+2+2=6 | 标准完成 | 仅报告 |
| [FreeVA: Offline MLLM as Training-Free Video Assistant](https://arxiv.org/abs/2405.07798v1) | 2024-05-14 | 不再训练的离线视频问答区分时序聚合和逐帧读出，2+2+2=6 | 标准完成 | 仅报告 |
| [Localizing Task Information for Improved Model Merging and Compression](https://arxiv.org/abs/2405.07813v1) | 2024-05-14 | TALL-mask 检查合并参数能否按任务较低成本恢复，3+2+2=7 | 深入完成 | 仅报告 |
| [Synergistic Integration of Coordinate Network and Tensorial Feature for Improving Neural Radiance Fields from Sparse Inputs](https://arxiv.org/abs/2405.07857v1) | 2024-05-14 | 小视角 NeRF 把全局坐标先验和多平面细节分开，2+2+2=6 | 标准完成 | 仅报告 |
| [RLHF Workflow: From Reward Modeling to Online RLHF](https://arxiv.org/abs/2405.07863v1) | 2024-05-14 | 在线迭代偏好时区分奖励配置、探索采样和反馈数据分布，3+2+2=7 | 深入完成 | 仅报告 |
| [Zero-Shot Tokenizer Transfer](https://arxiv.org/abs/2405.07883v1) | 2024-05-14 | 分词器转换预测输入与输出 embedding，而非只替换词表 ID，3+2+2=7 | 深入完成 | 仅报告 |
| [Improving Multimodal Learning with Multi-Loss Gradient Modulation](https://arxiv.org/abs/2405.07930v1) | 2024-05-14 | 多模态梯度权重同时参考各自单模态目标和联合失配，2+2+2=6 | 标准完成 | 仅报告 |
| [Active Learning with Simple Questions](https://arxiv.org/abs/2405.07937v1) | 2024-05-14 | 主动学习的查询族表达能力本身影响标签预算和可实现性，2+2+2=6 | 标准完成 | 仅报告 |
| [RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors](https://arxiv.org/abs/2405.07940v1) | 2024-05-14 | 文本来源检测在固定误报率下仍需按未知语料及模型分层验收，2+2+2=6 | 标准完成 | 仅报告 |
| [Compressed Online Learning of Conditional Mean Embedding](https://arxiv.org/abs/2405.07432v1) | 2024-05-14 | 在线条件均值嵌入给字典收缩和误差累计各自 budget，2+2+2=6 | 标准完成 | 仅报告 |
| [Efficient Matrix Factorization Via Householder Reflections](https://arxiv.org/abs/2405.07649v1) | 2024-05-14 | Householder 因子表示用有限反射长度约束近似矩阵计算，2+2+2=6 | 标准完成 | 仅报告 |
| [Localized Adaptive Risk Control](https://arxiv.org/abs/2405.07976v1) | 2024-05-14 | 在线风险校准的局部分布保证与全局平均分开，2+2+2=6 | 标准完成 | 仅报告 |
| [ISFL: Federated Learning for Non-i.i.d. Data with Local Importance Sampling](https://arxiv.org/abs/2210.02119v3) | 2024-05-14 | ISFL 的同配置加入非重要采样基线和真实拆分假设，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [Bayesian Optimization with Formal Safety Guarantees via Online Conformal Prediction](https://arxiv.org/abs/2306.17815v2) | 2024-05-14 | 约束观测噪声上界未知时增加独立噪声样本的不确定度，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [AudioLDM 2: Learning Holistic Audio Generation with Self-supervised Pretraining](https://arxiv.org/abs/2308.05734v3) | 2024-05-14 | AudioLDM 2 新增两个用参考音频表征直接驱动解码的诊断分支，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [LiveTune: Dynamic Parameter Tuning for Feedback-Driven Optimization](https://arxiv.org/abs/2311.17279v2) | 2024-05-14 | LiveTune 新对照把动态调参的反馈、操作者和运行预算写入设置，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [SparseGS: Real-Time 360{\deg} Sparse View Synthesis using Gaussian Splatting](https://arxiv.org/abs/2312.00206v2) | 2024-05-14 | SparseGS 新增锋化可微深度与重投影约束，分开验证两个改变，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [CompactifAI: Extreme Compression of Large Language Models using Quantum-Inspired Tensor Networks](https://arxiv.org/abs/2401.14109v2) | 2024-05-14 | CompactifAI 增三种压缩工件对照并单测逐层截断敏感性，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [A Dense Reward View on Aligning Text-to-Image Diffusion with Preference](https://arxiv.org/abs/2402.08265v2) | 2024-05-14 | 扩散偏好训练进一步检测早步折扣的非单调性，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [Self-Reflection：有真值触发时分开重试与反馈](https://arxiv.org/html/2405.06682v1) | 2024-05-14 | 错题二次回答本身带来收益，需要对照额外反馈的信息。 2+2+2=6 | 标准完成 | 仅报告 |
| [ERAGent：历史近邻触发与 NLI 去噪分开验](https://arxiv.org/html/2405.06683v1) | 2024-05-14 | 近邻计数只触发检索，额外过滤可能压低单轮召回。 2+2+2=6 | 标准完成 | 仅报告 |

## 4. 证据与知识整合

### [GPT-4o 初次公开技术报告](https://web.archive.org/web/20240513173656id_/https://openai.com/index/hello-gpt-4o/)

I-GPT4o。同期作者正文 Model capabilities / Model availability 和官方现场分别支持传统语音模式三模型串行、文本中间表示漏过音调等非文本信号，以及 GPT-4o 同一网络处理各模态。原称音频最低 232 ms／平均 320 ms，旧 GPT-3.5／GPT-4 语音模式平均 2.8／5.4 s，缺相同端点硬件与分位条件。日内公开 API/ChatGPT 为文本及图输入、文本输出，音频视频的实时演示和后续交付独立。SDK 1.29.0 #1417 加 GPT-4o alias 与 dated snapshot；tiktoken 0.7.0 的 o200k_base 属本族实际词表与边界变更，原选句 token 数不外推语种均值或全链延迟。[公开视频](https://www.youtube.com/watch?v=DQacCB9tDaw) · [1.29.0 精确差分](https://github.com/openai/openai-python/compare/v1.28.2...v1.29.0.patch) · [tiktoken 0.7.0](https://pypi.org/project/tiktoken/0.7.0/) · [精确差分](https://github.com/openai/tiktoken/compare/0.6.0...0.7.0.patch)

已有覆盖，Ch42 的语音级联可观察性、共用状态及全链延迟验证。 `INFER-REQUEST-LIFECYCLE` [对应章节](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#pipeline-fusion减少-handoff也收紧-failure-domain)

### [OpenAI Python 1.30.0](https://pypi.org/project/openai/1.30.0/)

I-OA1300。v1.29.0→v1.30.0 #1420 的生成类型 RunStatus 增 incomplete，sync/async runs.poll 的集合均将其作为返回端点。已有 max_prompt/max_completion 可在参数文档触发不完整，旧文档对这个情况的描述不等此版本 SDK 已可返回；同次 Batch 引入 embeddings/completions 路径的类型范围单独。支持客户端分支语义，没有服务状态首次变更、工具成功或重试同一状态的实测。[精确差分](https://github.com/openai/openai-python/compare/v1.29.0...v1.30.0.patch)

仅报告，版本化消费者补丁和既有工作结果语义一致。

### [Gemini Python 0.5.3](https://pypi.org/project/google-generativeai/0.5.3/)

I-G053。PyPI wheel 05-13T20:59:47.605587Z，摘要绑定实际包。count_tokens 使用与生成相同配置合成 generate_content_request，返回原服务计数；response_schema 接受转发 protobuf 或在受支持类、容器和字段表达中构造成 Schema。upload_file 的 resumable 默认 True 且可改；仅这个 SDK 包，不证稳定模型支持、完整 JSON Schema、上传恢复范围、OCR/API 质量或排队费用。权限适配限有权资源，绝不是授权保证。[精确差分](https://github.com/google-gemini/deprecated-generative-ai-python/compare/v0.5.2...v0.5.3.patch)

仅报告，具体客户端升级，长期知识两层 schema 与服务接口已分开。

### [文心千帆 Python SDK 当日文档变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)

I-BaiduSDK。正式日期日志 2024-05-14 的 Python SDK 文档行把 logprobs/top_logprobs 请求、finish_reason/search_info/flag/function_call 响应和两种端点的 ERNIE-4.0-8K（抢占式）支持范围列出。同日 prompt 模板加入独立的超参数状态和数据，并调整标签字段。0.3.11 与 0.3.12 的实际 wheel 发布在 05-09 与 05-17 BJT，日期中间无 Python 发行，旧 Chat 提供一般 kwargs 不是这些字段已由同日安装包或模型实现的证据。仅取接口文档契约，不把 tool 请求等同执行或加置信即校准。[Qianfan 0.3.11](https://pypi.org/project/qianfan/0.3.11/) · [Qianfan 0.3.12](https://pypi.org/project/qianfan/0.3.12/)

仅报告，请求和结束状态的实际约定，未独立调用服务。

### [decoupleQ 发布增补的 Task B 对照](https://github.com/ByteDance-Seed/decoupleQ/commit/8b8754a4051accb1153ece5b925e2ba37d26e9e6)

I-SeedASR。`8b8754a` 本轮公开原推送 05-14T08:04:46Z。旧 v1 §§3.2/4.1/T1 只有 Task A 的 13B ASR WER 6.68/6.70，§4.2 有同思路的有标签视觉微调。此次 README「Updates」加第二个 ASR 任务的两子域。Task B BF16 WER 为 5.86/11.43，W2A16g64 为 5.87/11.56，冻结整数部分、只调浮点部分后为 5.77/11.43。标注的 32 与 32+5 小时是量化/后调费用。只有私有任务的作者控制，未披露可复算模型和数据，不能用于开放模型容量、推理加速或跨域质量保证。Task A 数字同原稿，仅去重；代码只改注释。[04 月 v1 §4.1](https://arxiv.org/html/2404.12759v1#S4.SS1) · [固定提交的原图](https://raw.githubusercontent.com/ByteDance-Seed/decoupleQ/8b8754a4051accb1153ece5b925e2ba37d26e9e6/imgs/private_exp.png) · [公开事件原档](https://data.gharchive.org/2024-05-14-8.json.gz)

仅报告，固定表示与适配的算法已在旧稿，当前新增的是受限任务复测。

### [On-the-fly Learning to Transfer Motion Style with Diffusion Models: A Semantic Guidance Approach](https://arxiv.org/abs/2405.06646v1)

N2。§3/Figs1–2 先造风格中性配对，再以风格保持目标对预训练运动扩散作测试时适配。§4 的动作内容、风格取样与人评独立，靠匹配姿态/数据来源的动画分支，费用要含每个新风格的适配，不作物理系统驾驶或运动能力证明。[精确正文](https://arxiv.org/html/2405.06646v1)

仅报告，Ch24 的生成条件与反馈边界不变。

### [Large Language Models as Planning Domain Generators](https://arxiv.org/abs/2405.06650v1)

N3。§3/Fig1 把描述生成成 PDDL 后用固定 planner 和参考域比，不同时把语法可解析、单个 plan 可解与所有动作正确等同。§4/Table1 分错误和缺失等类别，原目标是有限测试域和初始状态，不是运行权限或可迁移到真实控制。[精确正文](https://arxiv.org/html/2405.06650v1)

仅报告，Ch79 的模拟计划和真实状态边界已覆盖。

### [ATG: Benchmarking Automated Theorem Generation for Generative Language Models](https://arxiv.org/abs/2405.06677v1)

N16。§3.1–3.3/Figs2–3 以 Metamath 定义给定前置声明的生成任务，验证器判证明脚本，另读定理与既有库的覆盖和新颖性。§§4–5 是固定库、模型和提示，形式合法不能自动衡量数学重要性或全部数学真值。[精确正文](https://arxiv.org/html/2405.06677v1)

仅报告，形式化验证仍依已声明目标。

### [Exploring the Compositional Deficiency of Large Language Models in Mathematical Reasoning](https://arxiv.org/abs/2405.06680v1)

N17。§2/Table1、§3/Table2–3 在概念题、原任务和由条件生成的陷阱问题间做控制，人群与模型分别评。局部原子题成功不保证组合，部分错是忽略约束或捏造假设；狭窄题型和来源，不把提示诱导值扩大为通用推理能力。[精确正文](https://arxiv.org/html/2405.06680v1)

仅报告，限受测评价人口和题型。

### [Fleet of Agents: Coordinated Problem Solving with Large Language Models using Genetic Particle Filtering](https://arxiv.org/abs/2405.06691v1)

N26。§§3–4/Fig1/T1–3 按打分产生、更新和重采样一组候选思路，并和独立采样、树展开的良性算术/解谜基线比较；调用和选择预算、GPT-3.5/GPT-4 与调参分别计，测试不能证明代理必然协作或搜索成本可忽略。[精确正文](https://arxiv.org/html/2405.06691v1)

仅报告，Ch79 的搜索环境、分支及核验职责已有，局部预算证据留存。

### [LLMs can Find Mathematical Reasoning Mistakes by Pedagogical Chain-of-Thought](https://arxiv.org/abs/2405.06705v1)

N37。§§3–5/Figs2–3 用分步提示区分类似核数学断言和理由，比较两阶段交互、普通 CoT 与作者任务的逐步错误标签。用同题选出错步和修复答案是两个问题，条件限受测数学轨迹/错误注入与模型。[精确正文](https://arxiv.org/html/2405.06705v1)

仅报告，误差检查与自修没有等价验收。

### [Hypothesis Testing Prompting Improves Deductive Reasoning in Large Language Models](https://arxiv.org/abs/2405.06707v1)

N39。§3/Fig2 对结论假设、逆向推理、给定事实检查设置单独阶段，§4 对比标准 prompting 与 CoT 用真实标签读成功/错误。作用限受测 RuleTaker 等规则口径和示例，程序或模型写出支持事实不保证可证。[精确正文](https://arxiv.org/html/2405.06707v1)

仅报告，Ch79 的可验证搜索已经分别设前提与检查。

### [Shared Virtual Memory: Its Design and Performance Implications for Diverse Applications](https://arxiv.org/abs/2405.06811v1)

N79。§2.1–2.4/Figs1–3/T1 的 Linux HMM 路径按页报告、按变长 range 迁移；驻留空间小于迁入段时依 least-recently-faulted 逐段驱逐，已迁入段常能消掉重复 fault。§3.1–3.4/Figs6–10 同实验从流式访问转到反复用旧块的 SGEMM 等，有反复驱逐和重新迁入。§4.1 的 SGEMM/Jacobi 改布局实测与 §4.2 未实现驱动建议分开。只读所测系统的 hipMallocManaged 主机→设备 demand migration，不外推 APU、P2P、所有驱动或现代 LLM 服务。2024-06-03 的 ACM 正式出版为后到渠道。[精确正文](https://arxiv.org/html/2405.06811v1)

仅报告，这个版本的管理粒度和硬件对照窄于 Ch54 一般迁移/工作集条件，不批准普遍 range 粒度或模型部署。

### [Aladdin: Joint Placement and Scaling for SLO-Aware LLM Serving](https://arxiv.org/abs/2405.06856v1)

N103。§§3–4 Eq1–6/Fig3 区分输入长度已知与输出估计，配置 TP worker 的每卡吞吐和阶段性瓶颈后，以批 prefill、decode iteration 与 KV 容量约束做请求装箱。§4.3 实际提前或超出估计时重新预测并重分尚未开始的新请求，不搬已执行请求。§5.2 heartbeat 规模计划不计 cold start 和换组成本。§6/Figs6–13 将 A100/V100 的单模型 Llama2 实测、扩规模模拟和线上调度开销 分开，不能用最多省卡的情形承诺任意 workload 或端到端延迟。[精确正文](https://arxiv.org/html/2405.06856v1)

已有覆盖，Ch56 的 Routing、Placement 与 Autoscaling 分责和新增请求后边际状态，另有输出估计供准入但不替代硬容量的条件。 `INFER-SCHEDULING` [对应章节](../../../../books/part-05-inference-system/56-inference-scheduling.md#routingplacement-与-autoscaling)

### [Non-confusing Generation of Customized Concepts in Diffusion Models](https://arxiv.org/abs/2405.06914v1)

N128。§4/Figs1–4 对通用与用户概念构造实例级混合，描述持有的对比/语义和模型适配，再核多对象 confusion、主体一致与生成保真。换同一语义类别并不保证恰当交换，限受测的图像概念和特定扩散适配，不把局部配对当普遍去混淆。[精确正文](https://arxiv.org/html/2405.06914v1)

仅报告，Ch24 的条件读出与跨主体一致性各保。

### [TAI++: Text as Image for Multi-Label Image Classification by Co-Learning Transferable Prompt](https://arxiv.org/abs/2405.06926v1)

N136。§3.1–3.3/Fig2、§4/Tables1–3 主设置从文字形成类别线索，另列有少量真实图像支持时的对照，并单看训练类别、跨域类别和 mAP。ViT/CLIP 与特定词表固定；文本代理和实际视觉支持不等价。[精确正文](https://arxiv.org/html/2405.06926v1)

仅报告，保受测视觉表征的迁移窄证据。

### [Identifying Key Terms in Prompts for Relevance Evaluation with GPT Models](https://arxiv.org/abs/2405.06931v1)

N141。§§3–4/Fig1/T1 实际对 prompt 字词/措辞作定点变化，读取 query/passage 相关性的人标对照，模型、shots、Rubric 与人标版本分别管。措辞相关效果不自动给可部署判卷规则，也不认为人群标签分布不受问题影响。[精确正文](https://arxiv.org/html/2405.06931v1)

仅报告，此处限作者评审用词实验。

### [Training-free Subject-Enhanced Attention Guidance for Compositional Text-to-image Generation](https://arxiv.org/abs/2405.06948v1)

N147。§3.2–3.3/Fig2 以多模态提示适配器编码参考，然后采样时用主体增强 attention，区分训练好的 adapter 和附加方法无需按用户主题重训。§4 对对象缺失/属性串扰和身份相似分别评，原图与条件影响输出，非通用身份保持。[精确正文](https://arxiv.org/html/2405.06948v1)

仅报告，Ch24 的分布采样及空间条件还按原职责。

### [Retrieval Enhanced Zero-Shot Video Captioning](https://arxiv.org/abs/2405.07046v1)

N202。§3/Fig2 使用冻结视觉与语言模型，先把时序视觉表示找近邻文本，作为后续描述上下文；§4 在原视频语料 downsample 和指标下比较检索加入。邻文本更像不能证明视频动作真实可读，需另验 hallucination 与时间定位。[精确正文](https://arxiv.org/html/2405.07046v1)

仅报告，既有检索生成链的受限零样本对照。

### [CoViews: Adaptive Augmentation Using Cooperative Views for Enhanced Contrastive Learning](https://arxiv.org/abs/2405.07116v1)

N234。§§3–4/Fig1 从样本特征预测两路增强选择和强度，bounded InfoNCE 奖励用于保持可区分且有用的正负样本。§5 在所列对照读取学习到的增强与策略训练费用，不能把较好代理指标当输入 invariance 或任意数据的质量。[精确正文](https://arxiv.org/html/2405.07116v1)

仅报告，限受测增强与任务。

### [Combining multiple post-training techniques to achieve most efficient quantized LLMs](https://arxiv.org/abs/2405.07135v1)

N242。§§3–5/Alg1/Tables1–2、Figs1–2 对输入/权重的缩放和后续固定点/MX GPTQ 改造，把 scale/granularity、再量化残差、重构 PPL 分开。OPT 和 LLaMA 的不同精度结果不能拼成同一受控效果，也没有用 PPL 严格证明部署 kernel 加速。[精确正文](https://arxiv.org/html/2405.07135v1)

仅报告，当前量化 owner 保校准和真实推理费用；新 evidence 是具体方法组合反例。

### [Learning Reward for Robot Skills Using Large Language Models via Self-Alignment](https://arxiv.org/abs/2405.07162v1)

N252。§4.1–4.2/Fig1 在既定良性操作任务由模型提出奖励形态，让实际环境回报约束后续参数学习。§5 的自对齐有模拟条件与所选技能，区分奖励代理和执行成功，需计二层优化成本，无现实机器人安全或部署许可。[精确正文](https://arxiv.org/html/2405.07162v1)

仅报告，Ch26 的策略任务和环境责任分开。

### [Enhanced Online Test-time Adaptation with Feature-Weight Cosine Alignment](https://arxiv.org/abs/2405.07171v1)

N257。§3.2–3.4/Figs1–3 识别高熵决策边界噪声与低熵但错误的两类样本，用 cosine feature–weight 对齐另构造更新。§4 数据漂移和多模型对照依测试流的顺序和统计，优化代理不等后验校准或恶化判定可省。[精确正文](https://arxiv.org/html/2405.07171v1)

仅报告，已知 test-time adaptation 的受测替代。

### [Differentiable Model Scaling using Differentiable Topk](https://arxiv.org/abs/2405.07194v1)

N267。§3.1–3.2/Eq1–4/T1 先映射重要性排名，再按 sigmoid 相对门槛形成软 mask，只有按选定 importance 得出的、假定不同分值的顺序参与门槛估计，importance 的 EMA 并非穿过排序求导。§§4–5 与 App.A.3.1/A.3.3 将已训 supernet 搜索、重新训练、MAC 预算和小范围实测 latency 预算分列；Llama 只在论文的剪枝模型和任务，有设备收益仍需核对硬化结构和内核。[精确正文](https://arxiv.org/html/2405.07194v1)

仅报告，保持特定代理、模型与搜索预算的组合，不将软门槛写成普遍结构选型或部署加速。

### [Building a Strong Pre-Training Baseline for Universal 3D Large-Scale Perception](https://arxiv.org/abs/2405.07201v1)

N271。§3/Fig2 用场景级语义一致性形成 3D 表示，和 frame-level 2D–3D 关系、跨场景原型几种方式分开；§4 的 ScanNet 场景和标签量限定效果。下游检测或语义分割应分读，不能等于新场景具物理正确性。[精确正文](https://arxiv.org/html/2405.07201v1)

仅报告，保读出受限范围。

### [Unified Video-Language Pre-training with Synchronized Audio](https://arxiv.org/abs/2405.07202v1)

N272。§3.2–3.4/Fig2 将局部遮蔽再建和全局 audio matching 加到既定 video–language 目标，比较标同步和有声信息对检索的不同影响。§4 文本找视频或音轨的分数依实际 dataset 及对比采样，不由某模态成绩授予事件因果推断。[精确正文](https://arxiv.org/html/2405.07202v1)

仅报告，Ch23 的音视频时序对齐与下游口径已有。

### [Ensemble Successor Representations for Task Generalization in Offline-to-Online Reinforcement Learning](https://arxiv.org/abs/2405.07223v1)

N280。§§4–5/Figs1–2 以 successor representations 复用旧数据的状态—未来特征，在线目标变化时再拟奖励与策略。实际 maze/MuJoCo 等任务的训练代价和性能限动力学相近条件，不推任意任务或通用迁移。[精确正文](https://arxiv.org/html/2405.07223v1)

仅报告，限普通环境的迁移比较。

### [Learnable Tokenizer for LLM-based Generative Recommendation](https://arxiv.org/abs/2405.07314v1)

N318。§2–3.1/Figs2–5 从项目表征生成离散标识，用协同正负约束和码字分布正则；§4 分检索推荐质量与码使用/长度对偏差比较。绑定特定离散索引和训练语料，不当成一般词表的 byte 覆盖或跨模型 id 兼容。[精确正文](https://arxiv.org/html/2405.07314v1)

仅报告，是推荐标识而非基础模型分词接口。

### [Can Language Models Explain Their Own Classification Behavior?](https://arxiv.org/abs/2405.07436v1)

N375。原方法让模型在指定词义或功能的设定下分类、解释，核用解释复现原模型行为，与解释可读性分开。§§3–5 的特定任务和模型、输入构造与解释生成设置限制结果，不能将自述当内部机制或自动审计真值。[精确正文](https://arxiv.org/html/2405.07436v1)

仅报告，Ch66 的代理评价边界已有。

### [MCS-SQL: Leveraging Multiple Prompts and Multiple-Choice Selection For Text-to-SQL Generation](https://arxiv.org/abs/2405.07467v1)

N395。原方法交替生成不同 prompt 候选并在可比较选项内另做模型选择，保 SQL 语义与固定测试数据库的执行准确率。作者 Spider/BIRD 的对照需要候选集和调用量可比，候选全错时排序不能验证正确，也无生产权限证据。[精确正文](https://arxiv.org/html/2405.07467v1)

仅报告，普通静态基准，动作提交边界仍需独立。

### [Strategic Data Ordering: Enhancing Large Language Model Performance through Curriculum Learning](https://arxiv.org/abs/2405.07490v1)

N407。§§3–5/Tables1–3 固定 Mistral-7B LoRA 设置，分语言统计、长度、外部评估等难度代理并检查顺序；Alpaca 与 Orca-Math 表的任务收益和方向并不通用，后续反例不能只用训练样本更难解释。[精确正文](https://arxiv.org/html/2405.07490v1)

仅报告，数据质量与课程相互混杂，限两种作者数据源。

### [OpenBot-Fleet: A System for Collective Learning with Real Robots](https://arxiv.org/abs/2405.07515v1)

N420。原系统 Pipelines / Deployment 公开普通低成本移动平台，将端侧操作日志与服务端训练、更新消费分开，通过受限走廊/房间任务观察数据规模和执行控制；不授实时协作、安全、环境可迁移或开放行动。[精确正文](https://arxiv.org/html/2405.07515v1)

仅报告，实体交互计算和数据产权不由示例推定。

### [SambaNova SN40L: Scaling the AI Memory Wall with Dataflow and Composition of Experts](https://arxiv.org/abs/2405.07518v1)

N422。§§II–V 分 150 个约 7B 专家、不同工作集进入 HBM、片上 SRAM 保存局部数据/融合、DDR 较大而带宽与冷装取舍。§VI 的八个受测 RDU、吞吐、容量及对照 GPU 配置须分别读。其专家是完整模型级，并非 Transformer 每层 token 路由；厂商成本和速度只限实测工作集。[精确正文](https://arxiv.org/html/2405.07518v1)

仅报告，Ch21 的 MoE 与 Ch55 的设备/存储分配分别负责，新工程组合留受测。

### [EMS-SD: Efficient Multi-sample Speculative Decoding for Accelerating Large Language Models](https://arxiv.org/abs/2405.07542v1)

N435。§3.1–3.2/Figs2–3 使用 unpad 的候选、各请求独立 KV 起点，把实际接受位置前进与 batch 最短接受长度分开，不改候选核验的责任。§4/T2–4 的 LLMA（检索候选）和小草稿模型对照分别给批量、接受与吞吐条件；没有实际长尾、多会话权限或任意随机采样结果等价的证据。[精确正文](https://arxiv.org/html/2405.07542v1)

仅报告，已有验证与逐请求提交 owner，限纸面配置。

### [MuMath-Code: Combining Tool-Use Large Language Models with Multi-perspective Data Augmentation for Mathematical Reasoning](https://arxiv.org/abs/2405.07551v1)

N440。§4/Fig2 双阶段先训较广数学文本再混合有/无代码样本，§5.4/T2–4 分训练分期、代码过程与伪答案引导影响，核普通密闭数学执行评估。代码“运行了”不认证数学、真实权限或外部工具可用。[精确正文](https://arxiv.org/html/2405.07551v1)

仅报告，适配材料和实际执行验收仍各自独立。

### [Hyperparameter Importance Analysis for Multi-Objective AutoML](https://arxiv.org/abs/2405.07640v1)

N480。§3 对各目标归一加权再分别用 fANOVA/消融路径描述重要性，§4–5 对耗时、公平和能耗形成不同选点。有限代理的观察不能推出固定总体特征因果，预算和选择准则需随用户工作点保存。[精确正文](https://arxiv.org/html/2405.07640v1)

仅报告，Ch66 分项评价口径依工作点。

### [Constructing a BPE Tokenization DFA](https://arxiv.org/abs/2405.07671v1)

N497。§3 Algorithm 1–2、§4 Theorem4.1、§5 L4/Theorem5.1–5.2。按规则优先序把合法连续两跳合为一跳，同时拆共享状态以排除会留下应合未合的路径。旧 2309.08715 形式化 tokenizer 的增量/转导，这里改变的是已到 token 序列的接受语言；真正依 proper dictionary 与上下文不变量，起始 n 状态与最大 target count k 给 n+k|D| 上界，边表和预处理仍计费。保不规范字典反例和实际 vocab/normalizer 协议，无真实吞吐验证。[精确正文](https://arxiv.org/html/2405.07671v1)

整合，Ch11 对应小节新增消费者验收的 canonical token 语言构造及上下文不变量，现有逐 ID 等价和切块回退继续适用。 `MODEL-TOKENIZER` [对应章节](../../../../books/part-02-model/11-tokenizer.md#从无状态预处理到会话级增量接口)

### [Establishing a Unified Evaluation Framework for Human Motion Generation: A Comparative Analysis of Metrics](https://arxiv.org/abs/2405.07680v1)

N500。§§2–3/T1 定义指标差别，引入 DTW 对齐路径内的差异，§4 的训练损失、类失衡和评价对照可能让 FID/覆盖/动作差异不一致。只针对所测合成动画和类别分布，不能证明现实运动的动力学或可辨识身份。[精确正文](https://arxiv.org/html/2405.07680v1)

仅报告，应用指标是已有生成分布评价的受限实例。

### [A Unified Sequence Parallelism Approach for Long Context Generative AI](https://arxiv.org/abs/2405.07719v1)

N517。§3 Algorithms1–2/Figs2–3 先在 Ulysses 子组 All-to-All 处理头/序列 view，再在另一子组 Ring 读 KV、随后反变换输出。因果序列重排时同步位置参数，实际 Q/KV 头数与 TP 限制还在。§4 的卡数、链路、forward/back 类型及 Llama3-8B 公开 GQA 正名和原文 MQA 误称分开，不能给最优通用拓扑或吞吐。[精确正文](https://arxiv.org/html/2405.07719v1)

已有覆盖，Ch36 在现序列切分统一处理 head 可除、流式环、拓扑与因果负载。 `TRAIN-DISTRIBUTED-TRAINING` [对应章节](../../../../books/part-04-training-system/36-distributed-training.md#序列切分容量工作量与就绪窗口不是同一约束)

### [Synthetic Test Collections for Retrieval Evaluation](https://arxiv.org/abs/2405.07767v1)

N536。§2.1–2.2/T1–3 对 TREC DL 2023 比人类和模型在真实/合成 query 的分档，§3 另看系统排名和模型偏倚。判断一致与排序可延续是独立待验结论，两者不把 GPT-4 标签或合成语料认作全部用户真实分布。[精确正文](https://arxiv.org/html/2405.07767v1)

仅报告，已有相关性评估对象和系统排序差别的具体实证。

### [DEPTH: Discourse Education through Pre-Training Hierarchically](https://arxiv.org/abs/2405.07788v1)

N549。§2/Fig1 将句初和句尾标记与分层阅读角色结合，训练中保留文本去噪再加入句序，§3/Figs2–5 比从头训练及继续预训练。篇章任务的收益与 GLUE 和预训练预算不同，特殊 token 改变也需绑定 checkpoint。[精确正文](https://arxiv.org/html/2405.07788v1)

仅报告，限训练目标和篇章对照。

### [FreeVA: Offline MLLM as Training-Free Video Assistant](https://arxiv.org/abs/2405.07798v1)

N552。§3 使冻结视觉语言模型读取作者选择的帧特征，§4/T1 单看可替换的 frame aggregation 路径，数据采样、问题长度、评级器和可见帧限制结果，不由离线静态问答推出可用长视频流处理。[精确正文](https://arxiv.org/html/2405.07798v1)

仅报告，Ch23 时序信息采样已有，限作者旧 checkpoint。

### [Localizing Task Information for Improved Model Merging and Compression](https://arxiv.org/abs/2405.07813v1)

N561。§3/T1 完全不重叠的参数训练并未自动提升 task arithmetic。§4 Eq1–5 对已有同 base task 向量，按原幅值与合并残量比较得到 task mask，阈值需验证集；§§5–6/T2–3 将 task reconstruction 存储和永久并入共识 mask 分开。ViT/T5 结果依受测任务，一套 mask 不保证所有关系或模型等价。[精确正文](https://arxiv.org/html/2405.07813v1)

仅报告，模型合并的受控反例和压缩工件边界仍归现 owner。

### [Synergistic Integration of Coordinate Network and Tensorial Feature for Improving Neural Radiance Fields from Sparse Inputs](https://arxiv.org/abs/2405.07857v1)

N581。§3.1–3.2/Figs2–3 联合 coordinate 网络与 tensorial 多平面表示再做稀疏观测重建，§4 比有限视角和局部细节的受测工作点。少量图像特征、空间先验及训练费用共同影响受测结果，真实几何未独立验证。[精确正文](https://arxiv.org/html/2405.07857v1)

仅报告，Ch25 的观测可辨识与外观分开，普通视图局部实验。

### [RLHF Workflow: From Reward Modeling to Online RLHF](https://arxiv.org/abs/2405.07863v1)

N582。原 §§2–4 的标量 Bradley–Terry 与对比偏好模型各有奖励/偏好性质，Algorithm1 的 enhancer 单列探索；实用轮回中温度、拒采和标签来源带来分布差。§5/Figs5–8/T2–5 以受测模型的长度偏置和公开对话任务为界，理论的 preference oracle 前提与工程近似分开。[精确正文](https://arxiv.org/html/2405.07863v1)

仅报告，Ch31/Ch34 的目标与在线覆盖已有，保现证据配方。

### [Zero-Shot Tokenizer Transfer](https://arxiv.org/abs/2405.07883v1)

N588。§3/Figs1–2 用旧 tokenizer 分解新 item，hypernetwork 从旧输入输出嵌入和语言信息预测新参数。§4/T1–5 分 XLM-R 适配复用、Mistral 对不同 tokenizers 的零样本与继续训练；需先预训练 hypernetwork，归一化和长度预算改变，零样本不能表示零成本、逐 token 等价或每个语言都不掉分。[精确正文](https://arxiv.org/html/2405.07883v1)

仅报告，Ch11 的词表—行号及迁移质量边界已覆盖，原证据有新受测预测器。

### [Improving Multimodal Learning with Multi-Loss Gradient Modulation](https://arxiv.org/abs/2405.07930v1)

N607。§§3–4/Eq5–7/Figs2–5 由各模态相对性能设置可变权重，与其他 gradient balancing 和固定融合比较。单模态和多模态分支目标、电算额外开销与 ECE 各自留账，只覆盖所测语音视觉分类而非一般融合排序。[精确正文](https://arxiv.org/html/2405.07930v1)

仅报告，Ch23 已说明多模态支配，上述用作有限训练侧例证。

### [Active Learning with Simple Questions](https://arxiv.org/abs/2405.07937v1)

N610。§§2–3/T1 把简单区域查询和假设类别复杂度、样本大小分开，分别分析区间并、轴对齐盒及高维半空间。被问者按原规则可靠回答、目标在假设类且维度有界时给理论；不等任意人评低成本或通用 few-shot。[精确正文](https://arxiv.org/html/2405.07937v1)

仅报告，限制有效提问的理论条件，不写通用训练。

### [RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors](https://arxiv.org/abs/2405.07940v1)

N612。仅取 §6/T4–5/Fig6 的未改动文本对照，按不同领域和基础/对齐生成模型分层，固定 5% FPR 的召回观察不能转成个体文本的来源真值或新分布校准。不接入规避设置、实现、复现和训练攻击。[精确正文](https://arxiv.org/html/2405.07940v1)

仅报告，保合规误判和分布变化的有限诊断。

### [Compressed Online Learning of Conditional Mean Embedding](https://arxiv.org/abs/2405.07432v1)

C699。§§3–4 压缩迭代时保持有限核字典，定量控制投影压缩阈值与随机近似误差，§5 的动态系统预测只覆盖作者内核和分布。少数据表示没有使核空间所有算子、无穷时间发散或预测误差自动受控。[精确正文](https://arxiv.org/html/2405.07432v1)

仅报告，现在线学习模型的局部估计条件。

### [Efficient Matrix Factorization Via Householder Reflections](https://arxiv.org/abs/2405.07649v1)

C717。原 §§II–V 在指定因子形状下构造和优化反射序列，用仿真区分准确性、表示大小及应用计算成本。选择因子数与结构独立于模型训练收益，矩阵分解结果不推出通用加速或实际 GPU kernel。[精确正文](https://arxiv.org/html/2405.07649v1)

仅报告，基础线代工具及成本对照，未替换训练计划。

### [Localized Adaptive Risk Control](https://arxiv.org/abs/2405.07976v1)

C740。§2.2–2.3/Theorems1–2 用核族的局部阈值和目标条件，带反馈更新后界住相应的长程风险；分开 i.i.d. 统计定理和任意序列加权风险界，保局部度量的残差、步长/正则及无法覆盖全部子群。仅取 §3.1 电力需求受控比较和数学例，分路到原算法，不入医疗或开放决策。[精确正文](https://arxiv.org/html/2405.07976v1)

仅报告，Ch66 组别和覆盖条件已有。

### [ISFL: Federated Learning for Non-i.i.d. Data with Local Importance Sampling](https://arxiv.org/abs/2210.02119v3)

R770。v2 已有本地重要权重、非 iid 类拆分简单对照和理论。v3 §V/Table IV/Fig5 加固定客户端与两 CIFAR Dirichlet 切分下非 IS 型方法比较。只采具体异质性设置的局部证据，不能从几条收敛曲线导出任意样本分布、全量通信或隐私保证。[前版](https://arxiv.org/html/2210.02119v2) · [精确正文](https://arxiv.org/html/2210.02119v3)

仅报告，保受测基线改动。

### [Bayesian Optimization with Formal Safety Guarantees via Online Conformal Prediction](https://arxiv.org/abs/2306.17815v2)

R806。v1 已给 noisy P-Safe-BOCP 和已知尾部上限。v2 §VI-B/Lemma2、Corollary1 对独立噪声样本估计尾界并加置信余量，在 Assumption1 下分别给可靠性和估计误差条件，样本量与余量需配。只取数学控制和良性模拟，不把统计风险转成真实系统安全保障。[前版](https://arxiv.org/html/2306.17815v1) · [精确正文](https://arxiv.org/html/2306.17815v2)

仅报告，原算法版本与定理加强下的适用范围。

### [AudioLDM 2: Learning Holistic Audio Generation with Self-supervised Pretraining](https://arxiv.org/abs/2308.05734v3)

R819。v2 在 LJSpeech TTS TIV 已有 GT-AudioMAE，v3 §V-A/B 的 TII–III 又给 AudioCaps 和 MusicCaps 的对应结果。用真实表示绕过预测器能分辨后段合成约束，但真实表征是从目标剪辑获得，不能当部署时只看文字的能力，也没有在所有指标都优于预测对应物。保模型规模、训练域及评分来源差异，CLAP 训练条件和 CLAP 评分可能同源。[前版](https://arxiv.org/html/2308.05734v2) · [精确正文](https://arxiv.org/html/2308.05734v3)

仅报告，分阶段输入的已有模型结论未改变，只增加精确的诊断对照。

### [LiveTune: Dynamic Parameter Tuning for Feedback-Driven Optimization](https://arxiv.org/abs/2311.17279v2)

R877。v1 已有不中断修改训练变量的机制。v2 §5.2–5.3/Figs5–6 新增使用明确受测计算配额的普通 gridworld 人工调参与小规模模型竞赛；可视化同给两组，但调参人经验和次数有限，训练量能变，不能将样本内收益当无主观成本的自动优化或硬件省电证据。[前版](https://arxiv.org/html/2311.17279v1) · [精确正文](https://arxiv.org/html/2311.17279v2)

仅报告，具体人群对照与额外成本的版本差额。

### [SparseGS: Real-Time 360{\deg} Sparse View Synthesis using Gaussian Splatting](https://arxiv.org/abs/2312.00206v2)

R878。v1 有 alpha-blended 深度、SDS 和漂浮 Gaussian 剪除。v2 §3.1–3.2/Fig2 用经指数重加权的深度近似主贡献而保多位置梯度，§3.4/Eq11–12 以预计深度尺度和相机几何投影至另视角，再施带 mask 的图像损失。App.H/TE 对比同 base 的 alpha-blend 与软锋化，§4.3/T3 的 Bonsai 叠加重投影变化只属该场景组，DTU 另分。相对单目估计和选定图像指标不认证绝对几何。[前版](https://arxiv.org/html/2312.00206v1) · [精确正文](https://arxiv.org/html/2312.00206v2)

仅报告，只新增深度 rendering/训练对照，保少视图和原单目先验限制。

### [CompactifAI: Extreme Compression of Large Language Models using Quantum-Inspired Tensor Networks](https://arxiv.org/abs/2401.14109v2)

R911。v1 已有 MPO 局部低秩分解、有限回训和 XSum/Gigaword 总结。v2 T1–2/Figs2–4 增不同张量化/混合 INT4 配置、一般问答/理解和推理耗时，补充 Fig5 的固定 MMLU 局部层试验。敏感性属所测层/任务，heal 数据、模型状态和 GPU 运行不同，不由跨任务指标变化推出无损压缩或可通用截断。[前版](https://arxiv.org/html/2401.14109v1) · [精确正文](https://arxiv.org/html/2401.14109v2)

仅报告，接受新增受测点，组合和可迁移性仍需独立测。

### [A Dense Reward View on Aligning Text-to-Image Diffusion with Preference](https://arxiv.org/abs/2402.08265v2)

R941。v1 已有 dense reward 视角与 γ 小于 1 的偏好目标。v2 App.C/Fig8 在单 prompt、同作者 ImageReward 教师和训练进程下比较 γ 0.8、0.9、1.0，0.8 在最初约 20% 进度改善更快，后半波动和终点给 0.9 优势。保同版本 Fig6b 多 prompt 的另一设置。App.D 的反馈循环只是讨论，代理曲线未证实真实人类偏好或训练效率跨任务可迁移。[前版](https://arxiv.org/html/2402.08265v1) · [精确正文](https://arxiv.org/html/2402.08265v2)

仅报告，受限敏感性反例，不把单 prompt 调参结果作为通用折扣选择。

### [Self-Reflection：有真值触发时分开重试与反馈](https://arxiv.org/html/2405.06682v1)

N19，[Tuesday 原榜](https://web.archive.org/web/20240514044806id_/https://arxiv.org/list/cs/new#item19)，精确 `2405.06682v1`。精确 v1 §§2.5/3–4、Figures 2–4：受测普通多选题先得基线答案，仅用已知正确标签标出错题，然后用 Retry 或含不同信息的反馈触发二次回答。原标签决定何时重试，已答对部分保留，不能据总体分数判断错误识别、向下改坏或任意多步纠错；在对应题型、模型和调用成本下，只重试已改善，因此额外信息的贡献必须对该分支读。

仅报告，保对照和阶段的有效范围。

### [ERAGent：历史近邻触发与 NLI 去噪分开验](https://arxiv.org/html/2405.06683v1)

N20，[Tuesday 原榜](https://web.archive.org/web/20240514044806id_/https://arxiv.org/list/cs/new#item20)，精确 `2405.06683v1`。精确 v1 §§3.3/3.7/4.2/5.2/6，Tables 1–2 和 Figure 5。用用户历史知识片段达到相似阈值的近邻计数决定要不要拉外部证据；单轮与多跳设置主要关闭这一 trigger，比较的是改写和检索候选过滤。单用 NLI 过滤在 NQ 受测切片可退步。§6 多轮比较才用历史回读／阈值消融，费用、命中、质量评价分开，阈值数量不能证明模型知道真相、历史片段适用或可泛化到未见用户；只保普通 QA，不录医疗例。

仅报告，保对照和阶段的有效范围。

## 5. 缺口与下一步

本窗终态保留项。腾讯混元整源按用户指令停止，无请求。Google Research 缺有公开边界的按日目录，MiniMax、Z.ai 早期 Research 和 Seed 缺余量目录，DeepSeek 缺 05-17 之前的部分日级 API 原档。缺档及停止身份不作正面证据、不改 Books、不支持无遗漏断言，只有取得相应原件或解除已停范围时定点重开。

GitHub core 在正常重置后使用同一 13 条仓库入口回读，全部返回 200、没有后页。具名改动按照源码、正式时间和已核重复家族受限处置。[原件与实际停点](../_sources/daily-20240515/SOURCE_EVIDENCE.md#仓库日期查询的恢复与具名差分)

窗外：Google I/O 官方直播房间 05-14T15:45:33Z 开始，但主活动日程是 17:00Z，技术稿精确 18:00Z 已是北京时间 05-15。Gemini／Vertex 日志只标 May 14，包分发和产品上线分别使用各自已有时间。MLSys 05-14 09:00 PDT 后的论文时段也在下一窗，旧论文仅作同家族处理。

## 6. 复核

复核者：/root（非本日作者）

结论：通过

- 从当期 CS 原页独立核 Tuesday 634 New、107 Cross、408 Replacement 共 1,149 唯一 ID。正文和候选表按链接重核配对，56 个 arXiv 身份均能回查原榜。总计 61 家族，46 New、3 Cross、7 重要修订及 5 工程，22 深入、39 标准。首批独立校准后的定点补证覆盖 N19/N20 的真值触发与近邻检索试验，重读同文的对照、反退和轮次边界。另复核旧会议同源、有限训练调度模拟与原版本修订的代表排除，保留主题筛选边界。
- 复核 GPT-4o 直播与当时技术原件、Gemini 官方活动和实际首次 SDK 工件并行时钟，分别核模型、文档与分发。重读 GitHub 正常限额后 13 个分支的实际范围、decoupleQ 同族公开事件和 Task B，而非重记两次初版。终态外部缺口和定点恢复条件见 §5。
- Ch11 `MODEL-TOKENIZER` 写前和实际写后已由非作者 /root 查验。旧转导表述邻处只增加 canonical BPE 接受语言段和唯一源标，保 05-01 已纳段。实际写前 `1a014a6c6c63…`，写后 `ac8971189bc6…`，Git index `62cc5f4f7469…`。GPT-4o 端到端职责与接口范围在 Ch42 已有明确论点，无另改书稿。V3、本地链接及 Git 双空白检查通过。
