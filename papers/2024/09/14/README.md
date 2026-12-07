# Daily Research — 2024-09-14

**规范：** V3
**窗口：** 2024-09-13 ～ 2024-09-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:04:21+08:00

## 1. 结论

北京时间 09-13 的 arXiv 星期五公告有 332 个新稿位置、65 个跨投位置和 222 个替换位置。窗内较早的一份回放仍显示星期四旧榜，按页内公告标题确定本次名单。筛选后保留 32 个家族，证据审阅 22 项深入及 10 项标准。日级目录的外部限制和后到事件见 §5。

OpenAI 的发布证据落在北京时间 09-13。将已公开的 o1-preview 和当时仍未上线的 o1 作者测试结果分开。DiTAS 在同一静态通道平滑之上还逐张量动态量化，该差别已写入 Ch49 并通过独立写前和写后检查。最终候选表和源边界已通过独立复核。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[API 变更日志](https://developers.openai.com/api/docs/changelog)、[初始发布](https://openai.com/index/introducing-openai-o1-preview/)、[研究原稿](https://openai.com/index/learning-to-reason-with-llms/)与[同日 SDK v1.45.0](https://github.com/openai/openai-python/releases/tag/v1.45.0)，核当期 System Card 和原发布证明。 | 已检查 | RSS 的站点时间字段和原公告 UTC 不同，旧 API 能力按同期文件，详见[时间证据](../_sources/daily-20240914/SOURCE_EVIDENCE.md#机构事件和日期)。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[09-12 12:30Z News 原站回放](https://web.archive.org/web/20240912123001id_/https://www.anthropic.com/news)，具名 09-10 [Workspaces](https://www.anthropic.com/news/workspaces)和 [SDK 历史](https://pypi.org/pypi/anthropic/json)。 | 已检查 | 当窗在可见主线、具名发布和 SDK 未见新候选；历史 News 回放及 Workspaces 为窗口前正控，其他目录不推全量。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[Blog 第 9 页](https://deepmind.google/blog/page/9/)、[Google Research 2024 年筛](https://research.google/pubs/?category=2024)和 [Gemini API 日志 09-13](https://aistudio.google.com/docs/changelog#09-13-24)。Compare Mode 是可视化 A/B 界面。 | 受阻 | Compare Mode 未描述新的评测协议；Research 年筛 730 项、49 页，缺按日在此历史窗口定位已查主题的可靠字段和同期窗口目录。 |
| SRC-META-AI | [FAIR Research 精选](https://ai.meta.com/research/)、[AI Blog 第 9–10 页](https://ai.meta.com/blog/?page=9)、[09 月工程归档](https://engineering.fb.com/2024/09/)。Source2Synth 的首版证据与 arXiv 当窗表合并。 | 受阻 | 当月工程索引有 09-10 数据中心实验和 09-17 Bento，FAIR 原日级论文目录未恢复。 |
| SRC-QWEN | [博客第 6 页](https://qwenlm.github.io/page/6/)的 Qwen2-VL 到 09-19 Qwen2.5，[主干 09-12～14](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-12&until=2024-09-14)与 [#188 patch](https://github.com/QwenLM/Qwen3-VL/pull/188.patch)。 | 已检查 | #188 当日合并改安装索引选项，最初 PR 前一日可见，无新框架二进制或 Qwen2-VL 模型。 |
| SRC-DEEPSEEK | [V2.5 官方公告](https://www.deepseek.com/en/news/deepseek-v2-5/)、[模型卡历史](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/commits/main)线索和[主干 09-12～14](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-09-12&until=2024-09-14)。 | 已检查 | 官方首发已是 09-05；主干日组无条目，模型 API 本次 503，未泛化到所有分支。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)的 09-02 接入至后继 2025，[API 日志](https://platform.kimi.com/blog/posts/changelog)可见 08-28～09-30 及[官方组织](https://github.com/MoonshotAI)。 | 已检查 | 可见平台范围无窗内具名发布，组织入口不代表代码历史覆盖。 |
| SRC-TENCENT-HUNYUAN | 按已有授权停止整源，未访问已识别同身份或另寻其他入口。 | 受阻 | 按 §5 约定的解锁方式恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[API 发布说明](https://docs.z.ai/release-notes/new-released)、[GLM-4](https://github.com/zai-org/GLM-4/commits/main/?since=2024-09-12&until=2024-09-14)和 [CogVideoX 主干](https://github.com/zai-org/CogVideo/commits/main/?since=2024-09-12&until=2024-09-14)。 | 受阻 | 现 Research/发布说明无可靠完整旧日目录，CogVideoX 具名训练变更作日期专项。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)2024 页位置 0/20/40 读 19/18/10，技术博客仅有 2/31；定点核 [Seed-Music 站点](https://seed.bytedance.com/en/seed-music)、[预印本 v1](https://arxiv.org/abs/2409.09214v1)与原工程组织。 | 受阻 | 旧目录有 09-13 标记但无当日技术正文访问证明；arXiv 是 09-17，demo 署 09-18。旧论文五项和博客余项没有可用标题和原日。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及 [ERNIE 主干 09-12～14](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2024-09-12&until=2024-09-14)，目标日无可见主干记录。 | 受阻 | 博客可见截面不覆盖历史当日，需同期月份目录或具名官方条目。 |
| SRC-XIAOMI-MIMO | [组织](https://github.com/XiaomiMiMo)和[首份所核模型技术稿](https://arxiv.org/abs/2505.07608v1)均从 2025 起。 | 不适用 | 无。 |
| SRC-MINIMAX | 英文与中文原新闻 API 第 9 页各 5 项，止于 2025-02／2024-10，双语第 10 页均空。[官方 Video-01](https://www.minimax.io/news/video-01)、[视频 API](https://www.minimax.io/news/video-generation-api)和[中文技术博客](https://www.minimaxi.com/blog)作日期复核。 | 受阻 | 现站迁移事件和 08-31 初版产品不能证明本窗有同角色新 API。同期日级目录仍缺。 |
| SRC-ARXIV | [当年公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)、[01:00 UTC 仍为 09-12 的回放](https://web.archive.org/web/20240913010025id_/https://arxiv.org/list/cs/new)、[08:04 UTC 为 09-13 的原榜](https://web.archive.org/web/20240913080449id_/https://arxiv.org/list/cs/new)。按实际 New、Cross、Replacement 并排筛主题、修订和纠错。 | 已检查 | 整个原 CS 列表已得，但不外推全学科及全球首次公开。版本与补检边界在[原始筛选](../_sources/daily-20240914/SOURCE_EVIDENCE.md)。 |
| 表外：[Microsoft WindowsAgentArena](https://github.com/microsoft/WindowsAgentArena) | 定点核原榜 N323 的公开评测工件和旧 Git 日片，保存普通桌面任务评价身份。 | 已检查 | 提交的 Git 时间不等外部首次可见，不把现有仓库当历史每个任务的复现。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI o1-preview 与 o1-mini 初始公开](https://openai.com/index/introducing-openai-o1-preview/) | 2024-09-13 | 把单次思考预算、多次候选共识、和发布模型身份分开。3 + 3 + 3 = 9。 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [现有章节](../../../../books/part-02-model/20-sampling.md#单轨迹控制何时多算何时提交)。Ch20 已区分单轨迹停止、跨样本候选预算和最终提交。 |
| [OneEdit: A Neural-Symbolic Collaboratively Knowledge Editing System](https://arxiv.org/html/2409.07497v1) | 2024-09-13 | 区分持久图知识的冲突处置与参数内改写。2 + 2 + 2 = 6。 | 深入完成 | 仅报告：`AGENT-MEMORY` [现有章节](../../../../books/part-07-agent/77-memory.md)。语义冲突和可回溯状态已需业务治理，作者小范围知识图结果不足批准可用编辑系统。 |
| [Token Turing Machines are Efficient Vision Models](https://arxiv.org/html/2409.07613v1) | 2024-09-13 | 在视觉栈中分开大容量记忆与本层重计算位置。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [现有章节](../../../../books/part-02-model/14-self-attention.md#路由改变前先区分可见边与读取偏好)。Ch14 的读取偏好、可见边和数据流保证分别验收，可承载该计算差。 |
| [Can We Count on LLMs? The Fixed-Effect Fallacy and Claims of GPT-4 Capabilities](https://arxiv.org/html/2409.07638v1) | 2024-09-13 | 确定性任务的结论也必须对随机输入人口分层。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已把评估构念、参照及实际信息条件分开，样例不替人口。 |
| [STAND: Data-Efficient and Self-Aware Precondition Induction for Interactive Task Learning](https://arxiv.org/html/2409.07653v1) | 2024-09-13 | 交互规则学习保留近似的多种可行泛化。2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。少量标注下的断言以及接受阈值依赖目标分类和工具交互，不宜迁移为通用模型自信。 |
| [DSBench: How Far Are Data Science Agents to Becoming Data Science Experts?](https://arxiv.org/html/2409.07703v1) | 2024-09-13 | 分析问题和提交预测的可验证结果使用不同评价器。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 评价构念、外部参照及执行条件分别绑定，任务门和对照可复用。 |
| [DiTAS: Quantizing Diffusion Transformers via Enhanced Activation Smoothing](https://arxiv.org/html/2409.07756v1) | 2024-09-13 | 跨步固定通道平滑与动态每张量量化运行分责。2 + 3 + 2 = 7。 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [现有章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)。实际增量为跨去噪时步编译的同一平滑尺度和逐张量动态整数尺度的分工，Ch49 已写并通过独立写前、写后复核。 |
| [Stable Language Model Pre-training by Reducing Embedding Variability](https://arxiv.org/html/2409.07787v1) | 2024-09-13 | 将 embedding 变动代理与真实梯度方差分开。2 + 2 + 2 = 6。 | 深入完成 | 仅报告：`TRAIN-PRETRAINING` [现有章节](../../../../books/part-04-training-system/28-pretraining.md)。词表内代理、初始化与多头分解的实测仍限 GPT-2 对照，不据此改通用预训练诊断。 |
| [Full-text Error Correction for Chinese Speech Recognition with Large Language Model](https://arxiv.org/html/2409.07790v1) | 2024-09-13 | ASR 长文本纠错分开同源、更新文本与困难集。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。评估对象、现实来源和实际参照需共同锁定，不能只看单句生成。 |
| [InterACT: Inter-dependency Aware Action Chunking with Hierarchical Attention Transformers for Bimanual Manipulation](https://arxiv.org/html/2409.07914v1) | 2024-09-13 | 手臂内与手臂间层次条件化的动作块。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已区分候选动作块、控制器和跨臂共同约束。 |
| [An Evaluation Framework for Attributed Information Retrieval using Large Language Models](https://arxiv.org/html/2409.08014v1) | 2024-09-13 | 用相同问题集比较先检索和后归因的支持。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已定义引用与独立主张支持、参考标注条件的评估。 |
| [Self-Supervised Learning of Iterative Solvers for Constrained Optimization](https://arxiv.org/html/2409.08066v1) | 2024-09-13 | 学 KKT 型迭代更新并保可行性和准确度的分账。2 + 1 + 2 = 5。 | 标准完成 | 仅报告：参数化优化的三个代理问题与受测求解器，对大模型训练/serving 没有直接净收益证据。 |
| [AudioBERT: Audio Knowledge Augmented Language Model](https://arxiv.org/html/2409.08199v1) | 2024-09-13 | 让文本知识模型在相关短语处显式取音频表征。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 已分开原始信号表征、对齐和消费。 |
| [ComAlign: Compositional Alignment in Vision-Language Models](https://arxiv.org/html/2409.08206v1) | 2024-09-13 | 局部实体属性与整图语言分数各自校验。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 已容纳身份保持与全局、局部 modality alignment 的区别。 |
| [Source2Synth: Synthetic Data Generation and Curation Grounded in Real Data Sources](https://arxiv.org/html/2409.08239v1) | 2024-09-13 | 把真实数据来源、可回答性和训练数据筛选绑在一起。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`TRAIN-SFT` [现有章节](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)。Ch29 已分训练样本覆盖、可解性、噪声和独立评估。 |
| [IFAdapter: Instance Feature Control for Grounded Text-to-Image Generation](https://arxiv.org/html/2409.08240v1) | 2024-09-13 | 将每个实例的外观提示绑定自己的空间范围。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已区分生成约束、局部条件参与和最终质量。 |
| [OmniQuery: Contextually Augmenting Captured Multimodal Memory to Enable Personal Question Answering](https://arxiv.org/html/2409.08250v1) | 2024-09-13 | 将多模态记录的片段和事件组合分开整理与检索。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-MEMORY` [现有章节](../../../../books/part-07-agent/77-memory.md)。Ch77 按原始记录与派生摘要分别维护证据身份、权限和更新。 |
| [Windows Agent Arena: Evaluating Multi-Modal OS Agents at Scale](https://arxiv.org/html/2409.08264v1) | 2024-09-13 | 桌面评估绑定隔离初态、观察接口与应用结果验证。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 评估对象及执行路径已经要求对环境初态、适配器和结果检查绑定。 |
| [Hand-Object Interaction Pretraining from Videos](https://arxiv.org/html/2409.08273v1) | 2024-09-13 | 把人手视频中的对象变化映射成机器人控制预训练信号。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已区分演示重定向、对象状态参照和实际控制回归。 |
| [AnySkin: Plug-and-play Skin Sensing for Robotic Touch](https://arxiv.org/html/2409.08276v1) | 2024-09-13 | 更换触觉接触表面后分开核信号漂移与策略适配。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已将传感器测量身份和行动政策能力分开。 |
| [StyleCrafter: Enhancing Stylized Text-to-Video Generation with Style Adapter](https://arxiv.org/html/2312.00330v2) | 2024-09-13 | 跨方法风格保持对比新增时序和内容的实测边界。重要修订，前版 2312.00330v1，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已要求分开评价条件注入、内容保持与实际生成质量。 |
| [LLM4VG: Large Language Models Evaluation for Video Grounding](https://arxiv.org/html/2312.14206v3) | 2024-09-13 | 由单视频数据集扩到不同来源的时间定位对照。重要修订，前版 2312.14206v2，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已把输入通道、测量对象与迁移人口的验证分开。 |
| [Beehive: A Flexible Network Stack for Direct-Attached Accelerators](https://arxiv.org/html/2403.14770v5) | 2024-09-13 | NoC 可编排输运与同 FPGA 固定管线的实际差距。重要修订，前版 2403.14770v4，不重复评分。 | 深入完成 | 仅报告：`INFER-TENSORRT-LLM` [现有章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)。只保同协议加速器收发的实现负担，不为书稿增加未验证的 LLM 网络设计。 |
| [CFG++: Manifold-constrained Classifier Free Guidance for Diffusion Models](https://arxiv.org/html/2406.08070v2) | 2024-09-13 | CFG++ 新增标准和少步采样的单独口径。重要修订，前版 2406.08070v1，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已分别组织生成路径、采样步数与条件控制。 |
| [AIC MLLM: Autonomous Interactive Correction MLLM for Robust Robotic Manipulation](https://arxiv.org/html/2406.11548v3) | 2024-09-13 | 机器人局部纠正把演示观察提升为按物件台架统计。重要修订，前版 2406.11548v2，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已有候选更新、观测闭环和低层真正执行的分工。 |
| [Pruning One More Token is Enough: Leveraging Latency-Workload Non-Linearities for Vision Transformers on the Edge](https://arxiv.org/html/2407.05941v3) | 2024-09-13 | 剪枝离线标定费用与新硬件/工作量条件分账。重要修订，前版 2407.05941v2，不重复评分。 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [现有章节](../../../../books/part-02-model/14-self-attention.md#路由改变前先区分可见边与读取偏好)。Ch14 已区分选择可见 token 与执行实际工作量，真实内核时延仍须直接测。 |
| [Do These LLM Benchmarks Agree? Fixing Benchmark Evaluation with BenchBench](https://arxiv.org/html/2407.13696v2) | 2024-09-13 | BenchBench 用反复抽取模型集合做一致性比较。重要修订，前版 2407.13696v1，不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 的比较身份已有模型人口、估计口径和不确定性要求。 |
| [LLM-enhanced Scene Graph Learning for Household Rearrangement](https://arxiv.org/html/2408.12093v2) | 2024-09-13 | 找关键帧和扩候选检索各对放置排序有何影响。重要修订，前版 2408.12093v1，不重复评分。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 观测和派生物体状态分层已覆盖检索校准和控制权限。 |
| [RAGent: Retrieval-based Access Control Policy Generation](https://arxiv.org/html/2409.07489v1) | 2024-09-13 | 把策略生成、机器复核和真正授权分开。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [现有章节](../../../../books/part-06-ai-infrastructure/72-security.md#agent-授权必须沿-delegation-chain-单调收窄)。Ch72 已要求授权由环境独立决定，模型生成只能作提议。 |
| [SimulBench: Evaluating Language Models with Creative Simulation Tasks](https://arxiv.org/html/2409.07641v1) | 2024-09-13 | 模拟类交互用对话脚本与 evaluator 分开测。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 测量构念、任务身份和 scorer 明示。 |
| [Towards Online Safety Corrections for Robotic Manipulation Policies](https://arxiv.org/html/2409.08233v1) | 2024-09-13 | 在线修正的障碍采样密度影响安全/任务双目标。2 + 2 + 2 = 6。 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已有策略候选与低层安全边界及实际可达检查的归属。 |
| [Touch2Touch: Cross-Modal Tactile Generation for Object Manipulation](https://arxiv.org/html/2409.08269v1) | 2024-09-13 | 触觉跨传感器生成须对照真实信号的下游功能。2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 的感知接口已有传感器身份、输入域和实际消费者的区别。 |

## 4. 证据与知识整合

### [OpenAI o1-preview 与 o1-mini 初始公开](https://openai.com/index/introducing-openai-o1-preview/)

本窗证据为公开发布、API 渠道和当期技术证据。[OpenAI 官方公告](https://twitter.com/OpenAI/status/1834278217626317026)及[开发者公告](https://twitter.com/OpenAIDevs/status/1834278699388338427)对应 09-12 17:09/17:11 UTC，即 BJT 09-13；原发布期 API 向 usage tier 5 开放，20 RPM，不支持 function calling、streaming 或 system messages。这是历史兼容边界。[研究正文](https://openai.com/index/learning-to-reason-with-llms/) Appendix A 把 AIME 2024 的 o1-preview 单样本 44.6、cons@64 56.7，与当时未发布 o1 的 74.4、83.3 分开。文章另报 1,000 重排的 93%，不能给 preview，也不能当成较长的一次内部思考。图示训练算力和测试算力变化来自作者有限实验，未公开完整算法、复现或广泛质量稳定性；普通写作也不总偏好 preview。[o1-mini](https://openai.com/index/openai-o1-mini-advancing-cost-efficient-reasoning/)作者标当期 API 价格低 80%，知识任务较弱；价格、单任务延迟例子和实用质量分别计。原 [09-12 System Card](https://cdn.openai.com/o1-system-card.pdf)只引用防御评测边界，易误拒/安全完成等不同分母不合到任务能力。

已有覆盖：`MODEL-SAMPLING` [现有章节](../../../../books/part-02-model/20-sampling.md#单轨迹控制何时多算何时提交)。Ch20 已区分单轨迹停止、跨样本候选预算和最终提交。

### [OneEdit: A Neural-Symbolic Collaboratively Knowledge Editing System](https://arxiv.org/html/2409.07497v1)

本窗证据为原榜 New 16。§§3.2–3.5 将编辑请求解释为图更新、规则冲突或者语言模型调用，知识图与已有权重负责不同状态；§4 Tables 1–3 另看单用户与多用户修改及显存、时间。评估使用作者构造图与编辑集合，规则互斥和用户范围必须外部控制，多个局部正确结果不能推出生产知识隔离。

仅报告：`AGENT-MEMORY` [现有章节](../../../../books/part-07-agent/77-memory.md)。语义冲突和可回溯状态已需业务治理，作者小范围知识图结果不足批准可用编辑系统。

### [Token Turing Machines are Efficient Vision Models](https://arxiv.org/html/2409.07613v1)

本窗证据为原榜 New 54。§3.2 把较少的工作 tokens 与较大的读写 memory stream 分开，重型 transformer 处理较短 stream，记忆使用轻量处理并以学习的 read/write 交换。§4.2 Tables 1–4 试读写、融合、tokens 和非线性，§4.3 Tables 5–6 在图像、分割任务中另算精度和 FPS。token 少并不免去读写或全图状态成本，也不能迁移为文本长程分布、整卡低延迟和跨架构结论。

已有覆盖：`MODEL-SELF-ATTENTION` [现有章节](../../../../books/part-02-model/14-self-attention.md#路由改变前先区分可见边与读取偏好)。Ch14 的读取偏好、可见边和数据流保证分别验收，可承载该计算差。

### [Can We Count on LLMs? The Fixed-Effect Fallacy and Claims of GPT-4 Capabilities](https://arxiv.org/html/2409.07638v1)

本窗证据为原榜 New 64。§§3–4 分别对计数、找最大值/中位数、排序与乘法按输入规模、数字位长及采样方式生成答有真值的问题。Tables 1–6 显示换输入规模或条件即能改变准确率和可见规律。随机抽输入的人口和固定 prompt 两层要分别锁定，批内样本多不能恢复未抽到的输入域。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已把评估构念、参照及实际信息条件分开，样例不替人口。

### [STAND: Data-Efficient and Self-Aware Precondition Induction for Interactive Task Learning](https://arxiv.org/html/2409.07653v1)

本窗证据为原榜 New 71。§§3–4 把若干兼容规则合在共享的近似 version space，置信度来自同侧候选一致与训练点关系。§5 Tables 1–2 比 holdout 完整性及错误复现，应用于作者教学任务和少样本表格，不证明任意假设类覆盖、概率校准或系统执行可靠性。

仅报告：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。少量标注下的断言以及接受阈值依赖目标分类和工具交互，不宜迁移为通用模型自信。

### [DSBench: How Far Are Data Science Agents to Becoming Data Science Experts?](https://arxiv.org/html/2409.07703v1)

本窗证据为原榜 New 89。§2 分出多文件分析和预测建模，分析有任务答复与语义匹配，建模依据独立隐藏测试评价提交结果，不能凭代码生成成功算完成。§3 Tables 4–6 及 3.4 条件化呈现建模/分析差距、错误和年别。人评一致性和排行榜来自有限样本，此处只采用隔离工作区中良性数据任务的评价方式，不外推已能承接真实数据工作。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 评价构念、外部参照及执行条件分别绑定，任务门和对照可复用。

### [DiTAS: Quantizing Diffusion Transformers via Enhanced Activation Smoothing](https://arxiv.org/html/2409.07756v1)

本窗证据为原榜 New 117。§§3.2–3.4 Eq. 4–8 按时步、样本和位置聚合各通道绝对最大值，保持未量化线性两侧相反缩放。映射后仍按真实激活张量动态作非对称整数量化，FC2 在线平滑，conditioning MLP 保 FP32。§4.1 Tables 1、4 的同 DiT-XL/2 条件（ImageNet 256、50 步、CFG 1.5、W4A8），单步 SmoothQuant FID 109.48～261.92，TAS 22.31，合完整方法 9.05，FP32 6.71。跨步校准不能免掉准备成本，FID 不证明真实算子或端到端净加速，权重 LoRA 补偿也与平滑分别处理。

整合：`INFER-TENSORRT-LLM` [现有章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)。实际增量为跨去噪时步编译的同一平滑尺度和逐张量动态整数尺度的分工，Ch49 已写并通过独立写前、写后复核。

### [Stable Language Model Pre-training by Reducing Embedding Variability](https://arxiv.org/html/2409.07787v1)

本窗证据为原榜 New 134。§§2.2–2.3 提议对每个 token 权重向量内的坐标求标准差，再取词表层分布统计。§3.1 是按头因子化 Q/K/V 投影，§3.2 使用独立初始化与归一假设；统计量不是即时梯度方差，也受词表。§4 Table 1、Figs. 2–3 在 384 宽 GPT-2 48/96/192 层训练比较，192 层基线五次失败未入该曲线，首十亿 token 有共同尖峰。同样趋势可作告警线索，不能变成任意模型训练稳定证明。

仅报告：`TRAIN-PRETRAINING` [现有章节](../../../../books/part-04-training-system/28-pretraining.md)。词表内代理、初始化与多头分解的实测仍限 GPT-2 对照，不据此改通用预训练诊断。

### [Full-text Error Correction for Chinese Speech Recognition with Large Language Model](https://arxiv.org/html/2409.07790v1)

本窗证据为原榜 New 135。§§II–IV 用不同语料切片区分短片拼接后需跨片上下文、线上文本变化和难错字。看文本 CER 与错误类型的差别，生成近义改写也可能抹掉原句信息。作者训练语料、短片识别和提示各有条件，不推广任意语种或生产可靠性。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。评估对象、现实来源和实际参照需共同锁定，不能只看单句生成。

### [InterACT: Inter-dependency Aware Action Chunking with Hierarchical Attention Transformers for Bimanual Manipulation](https://arxiv.org/html/2409.07914v1)

本窗证据为原榜 New 187。§§3–4 Hierarchical Attention Encoder 先分别编码手臂，再让相关性互通，多臂 decoder 把各视觉、本体状态加到动作 chunk 预测。Tables 1–3 含模拟、真实台架、移除层次设计或训练选择的消融。只采用具体受控协调子任务；提高任务完成与控制时限、触感安全属不同判据。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已区分候选动作块、控制器和跨臂共同约束。

### [An Evaluation Framework for Attributed Information Retrieval using Large Language Models](https://arxiv.org/html/2409.08014v1)

本窗证据为原榜 New 223。§2.3 把 direct generate、先检索生成与先生成再检索引文三个角色分开，§§2.5、3 Tables 2–3 逐项看人工/自动支持与检索。生成→检索排序并不把文献证据放回生成实际条件，NLI 与标注差异也限制自动断言。结果只限当期 HAGRID、模型与条件。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已定义引用与独立主张支持、参考标注条件的评估。

### [Self-Supervised Learning of Iterative Solvers for Constrained Optimization](https://arxiv.org/html/2409.08066v1)

本窗证据为原榜 New 242。§§4–5 把一阶最优条件重写为迭代残差，使用无需成对最优解的训练目标，并分开学初值和迭代修正。§6 Tables 1–2 对普通 QP 和非凸测试同时核可行、目标误差与时间。有限残差和加速不等全局最优或任意输入稳定收敛。

仅报告：参数化优化的三个代理问题与受测求解器，对大模型训练/serving 没有直接净收益证据。

### [AudioBERT: Audio Knowledge Augmented Language Model](https://arxiv.org/html/2409.08199v1)

本窗证据为原榜 New 292。§II-B 用语言片段检测器决定何时引入 CLAP 音频知识，§IV 另分 AuditoryBench 或检测器本身评价。与纯文本及不同数据质量对照只支持部分音频属性，句中表述和实际信号不是同一证据。

已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 已分开原始信号表征、对齐和消费。

### [ComAlign: Compositional Alignment in Vision-Language Models](https://arxiv.org/html/2409.08206v1)

本窗证据为原榜 New 295。§III 拆图像局部物体和对应词组，设计局部及全局对齐和推理打分。§IV-C–E 拿检索、组合性基准和去掉分量分别对照，英文自然语言片段及定位误差仍能污染配对。不能由全图相似或受测措辞推完备组合推理。

已有覆盖：`MULTIMODAL-REPRESENTATION` [现有章节](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#为什么文本-token-的经验不能直接复制)。Ch23 已容纳身份保持与全局、局部 modality alignment 的区别。

### [Source2Synth: Synthetic Data Generation and Curation Grounded in Real Data Sources](https://arxiv.org/html/2409.08239v1)

本窗证据为原榜 New 310。§§3–4 从真实文档／表构造合成数据，保范围及可答性，分别在多跳证据找桥实体和表 QA 检查目标。§6 Tables 1–3 的小量调优、排除不合格样例及更难题的差异由 HotPotQA 与 WikiSQL 支持。合成答案或结构可执行仍可能是假依据，比例收益不换算普遍标注替代。

已有覆盖：`TRAIN-SFT` [现有章节](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难)。Ch29 已分训练样本覆盖、可解性、噪声和独立评估。

### [IFAdapter: Instance Feature Control for Grounded Text-to-Image Generation](https://arxiv.org/html/2409.08240v1)

本窗证据为原榜 New 311。§3.3 将实例 appearance tokens 跟局部 semantic map 绑定，§4 对照原 grounding、生成匹配和图像质量。框或 mask 提高放置控制不保证重叠区域的身份无串扰，评价集限制外观细节和多个同类实例。

已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已区分生成约束、局部条件参与和最终质量。

### [OmniQuery: Contextually Augmenting Captured Multimodal Memory to Enable Personal Question Answering](https://arxiv.org/html/2409.08250v1)

本窗证据为原榜 New 316。§§3–5 的日记证据给 atomic context、composite event 与外部语义补充不同角色。实验用独立原始记录和派生事件结构答复，派生关联仍可猜错，问答满意度和来源正确性分别验收。论文小样本和实验人口不证明真实记录的保密、完整或持久记忆准确。

已有覆盖：`AGENT-MEMORY` [现有章节](../../../../books/part-07-agent/77-memory.md)。Ch77 按原始记录与派生摘要分别维护证据身份、权限和更新。

### [Windows Agent Arena: Evaluating Multi-Modal OS Agents at Scale](https://arxiv.org/html/2409.08264v1)

本窗证据为原榜 New 323。§3 跨应用任务使用相同 Windows VM 初态和受限交互，评估器检查任务结果，§4 与 Appendix A.5 分开人类短时结果、不同观察接口和 baseline 模型。执行通过是一套固定测试的证据；屏幕、结构信息和平台配置会改变可完成性，不把自动化覆盖、并行评测等待时间或隔离环境当真实办公权限与可靠性。只采用普通任务效果和评估设计。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 评估对象及执行路径已经要求对环境初态、适配器和结果检查绑定。

### [Hand-Object Interaction Pretraining from Videos](https://arxiv.org/html/2409.08273v1)

本窗证据为原榜 New 329。§§3.1–3.3 提取人手和对象 3D 关系，再映射到机器人对象相对状态，作为轨迹预训练而非直接把像素匹配送到执行。§5 Table 1 实台架对照只保明示输入不同、每项 20 rollouts 的观察，§5.2–5.3 仿真分别比较演示引导和 hand-only prior。标注和几何映射受视角遮挡、机器人平移与表征影响，不能证明通用跨设备闭环。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已区分演示重定向、对象状态参照和实际控制回归。

### [AnySkin: Plug-and-play Skin Sensing for Robotic Touch](https://arxiv.org/html/2409.08276v1)

本窗证据为原榜 New 330。§V-A/C/D 分别测试多传感器、更换条件和策略跨实体。只记录可替换式磁触觉在作者范围内的数据接口，安装方向和固定位置仍影响信号，已学策略的某些对照可迁移不能证带载安全和任意设备即插即用。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已将传感器测量身份和行动政策能力分开。

### [StyleCrafter: Enhancing Stylized Text-to-Video Generation with Style Adapter](https://arxiv.org/html/2312.00330v2)

本窗证据为原榜 Replacement 438。相对 [v1](https://arxiv.org/html/2312.00330v1)，双 cross-attention、尺度预测和参考图数并非新增。v2 Appendix C.3 Tables S6–S7 新增与图像／视频 style transfer 的直接比较；主文合并原 T2V 表。作者的 CLIP 对齐、风格分类与用户时序偏好涉及不同难度和候选图，现有尺度不变更统一质量判断。

已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已要求分开评价条件注入、内容保持与实际生成质量。

### [LLM4VG: Large Language Models Evaluation for Video Grounding](https://arxiv.org/html/2312.14206v3)

本窗证据为原榜 Replacement 443。相对 [v2](https://arxiv.org/html/2312.14206v2)，本版 §6 Supplementary/Table 7 新增 ActivityNet-Captions 的时间定位对照，Charades-STA 的原视觉描述通道与长度比较是前史。另一组可见趋势使输给视觉编码或给语言模型的描述方式更易分开判断，两个 benchmark 无共同视频长度人口保证。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 已把输入通道、测量对象与迁移人口的验证分开。

### [Beehive: A Flexible Network Stack for Direct-Attached Accelerators](https://arxiv.org/html/2403.14770v5)

本窗证据为原榜 Replacement 467。相对 [v4](https://arxiv.org/html/2403.14770v4)，原 NoC tile 顺序、UDP/IP、TCP 与 KV witness 已有。v5 §VII-C 新增 Beehive UDP 图和固定管线反事实，同时列 NoC UDP 工作点。只保模块化有具体开销的同 FPGA 比较，不由不同机栈、包长或受控 app 推分布式推理吞吐、跨设备网络保证。

仅报告：`INFER-TENSORRT-LLM` [现有章节](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准深度必须覆盖共享权重实际被调用的次数)。只保同协议加速器收发的实现负担，不为书稿增加未验证的 LLM 网络设计。

### [CFG++: Manifold-constrained Classifier Free Guidance for Diffusion Models](https://arxiv.org/html/2406.08070v2)

本窗证据为原榜 Replacement 493。相对 [v1](https://arxiv.org/html/2406.08070v1)，原 CFG++ 用引导结果定下一步干净估计、用无条件分量处理重新加噪的机制已在。v2 §3.2 Table 2/Fig. 5 明列 SDXL-Lightning 加速工作点，对照标准 DDIM、反演与编辑仍分开。把引导系数、求值次数、prompt 样本与生成指标共同锁定，不整理为任何 solver 都在流形或更快的证明。

已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [现有章节](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型)。Ch24 已分别组织生成路径、采样步数与条件控制。

### [AIC MLLM: Autonomous Interactive Correction MLLM for Robust Robotic Manipulation](https://arxiv.org/html/2406.11548v3)

本窗证据为原榜 Replacement 496。相对 [v2](https://arxiv.org/html/2406.11548v2)，v3 Appendix F Table 3 将旧稿少量实机纠正示例扩为特定物件成功率，Appendix C 单列可移动性消融。保持台架数据、几何提议和最后实际控制分开，模型建议位置/朝向的改动不能保证接触安全或误差自动恢复。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已有候选更新、观测闭环和低层真正执行的分工。

### [Pruning One More Token is Enough: Leveraging Latency-Workload Non-Linearities for Vision Transformers on the Edge](https://arxiv.org/html/2407.05941v3)

本窗证据为原榜 Replacement 505。相对 [v2](https://arxiv.org/html/2407.05941v2)，离线找 latency plateau 和线上执行 token 剪枝本已有。v3 §§3.1–3.2 把原埋在说明中的两个离线估计与线上剪枝写成算法，§4 Table 6 单独计精度退化估计和时延 profiling 时间。效用依赖工作量、设备与真实 kernel；剪多一个 token 只有跨越所测边界时有可能减少时间，不替责任和整任务质量。

已有覆盖：`MODEL-SELF-ATTENTION` [现有章节](../../../../books/part-02-model/14-self-attention.md#路由改变前先区分可见边与读取偏好)。Ch14 已区分选择可见 token 与执行实际工作量，真实内核时延仍须直接测。

### [Do These LLM Benchmarks Agree? Fixing Benchmark Evaluation with BenchBench](https://arxiv.org/html/2407.13696v2)

本窗证据为原榜 Replacement 510。相对 [v1](https://arxiv.org/html/2407.13696v1)，阈值、模型粒度和同质人口问题原已存在。v2 Fig. 1 给出组合实践前后、不同模型子集的标准差差异，Fig. 7 改为多个 holistic benchmark 汇合作参考。较稳定的相关系数仍不是构念真值，样本族、关联指标和参考集合决定可采范围。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 的比较身份已有模型人口、估计口径和不确定性要求。

### [LLM-enhanced Scene Graph Learning for Household Rearrangement](https://arxiv.org/html/2408.12093v2)

本窗证据为原榜 Replacement 531。相对 [v1](https://arxiv.org/html/2408.12093v1)，局部对象 affordance 和全局放置评分仍然同核；v2 Appendix A 新 Figs. 11–12 对关键帧与检索数分开消融，补流程算法。室内台架的排序 NDCG 不能代当前物体可抓、实际归置或安全批准。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 观测和派生物体状态分层已覆盖检索校准和控制权限。

### [RAGent: Retrieval-based Access Control Policy Generation](https://arxiv.org/html/2409.07489v1)

本窗证据为原榜 New 13。§§3.5–3.6 学习型验证器识别生成规则各字段中的不符合项，再在有限条件纠正。§5.2.3 Table 6 识别错误策略与识别正确策略 F1 分别是 99% 和 83%，有把正确输入判断为缺规则的误报。作者评估为切分后的句子和规则对，不证明多规则冲突、完整性、真实运行权限或安全校验；只保独立审阅及人工确认的工程边界。

已有覆盖：`PLATFORM-SECURITY` [现有章节](../../../../books/part-06-ai-infrastructure/72-security.md#agent-授权必须沿-delegation-chain-单调收窄)。Ch72 已要求授权由环境独立决定，模型生成只能作提议。

### [SimulBench: Evaluating Language Models with Creative Simulation Tasks](https://arxiv.org/html/2409.07641v1)

本窗证据为原榜 New 66。§§2–4 从话轮构造固定任务脚本，再令一套模型扮演用户、另一模型评判输出，比较任务和脚本难度，Table 1 的胜负依受测裁判和采样。只采用良性、离线文本模拟的评测边界，不把脚本上的合理输出当外部执行、更高环境权限或真实完成状态。

已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [现有章节](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合)。Ch66 测量构念、任务身份和 scorer 明示。

### [Towards Online Safety Corrections for Robotic Manipulation Policies](https://arxiv.org/html/2409.08233v1)

本窗证据为原榜 New 307。§III 把策略提议交给独立运动学约束器，§IV Table I 在所设台架障碍比较碰撞与成功。Appendix C 过少的点可能令任务成功率变为 0，过多又会出现碰撞，说明两项判据不能合并。采用局部验收反例，固定物件、标定和可观测约束，不推任意障碍、接触安全或全局可达。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 已有策略候选与低层安全边界及实际可达检查的归属。

### [Touch2Touch: Cross-Modal Tactile Generation for Object Manipulation](https://arxiv.org/html/2409.08269v1)

本窗证据为原榜 New 325。§III 采集对应触觉测量对，并测试用生成表征向已有姿态读出转接。§IV Table II 另列持出抓取和工具的视觉相似及姿态估计，§V 保留模糊几何和计量偏差。生成接近不能证在线真值、跨设备任意迁移或操控安全。

已有覆盖：`MULTIMODAL-EMBODIED-VLA` [现有章节](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#闭环中的候选修正与执行交接)。Ch26 的感知接口已有传感器身份、输入域和实际消费者的区别。

## 5. 缺口与下一步

**本窗终态保留项。** 下列项目不用于正面证据、Books 或无遗漏断言。取得条件内原件或授权时在相应 §2 行定点重开。

- Google Research 年份分组、FAIR 精选、Z.ai 现行 Research / 发布日志及 ERNIE 现行博客没有可定位的同期完整日目录；Seed 可见 47/52 项论文、2/31 项旧博客。仅在取得能绑定窗口的同期官方目录、具名日期及原件时再检查相应来源。
- Seed-Music 现有目录挂 09-13 来源日，但未取得该时段公开的正文或 demo。[09-17 cs.SD 原榜](https://web.archive.org/web/20240917102717id_/https://arxiv.org/list/cs.SD/new#item2)及 DataCite 登记支持北京时间 09-17 的精确公告，站上 demo 署 09-18。09-13T22:06:18Z 字段只是 v1 提交。取得同期可查原始快照才重开 09-13 官方站线索，不能让后到论文反向入窗。正式论文与 demo 按真实日另走。
- CogVideoX 的 b8001a7 是真实 I2V 训练代码差额，当前只有 Git author/commit date，定点公开事件正常取得受阻。[次日 #287](https://github.com/zai-org/CogVideo/pull/287)含同 SHA，能限定 09-14 当日公开集成的下游角色；不能倒推早日推送。只有按本窗定日的 public push、PR 发布或同步工件才能重开本日。[日期记录](../_sources/daily-20240914/SOURCE_EVIDENCE.md#机构事件和日期)
- MiniMax 视频 API 的同期工件缺失；需当期接入正文、早期 SDK 或有可定时公开记录的工件。已证旧产品与较晚营销只支持身份和日期区分。
- 保持腾讯混元整源、其已识别同身份及已经明确停止的 OpenReview 记录，不继续尝试；接受明确授权与可正常访问的源材料后按原项目恢复条件定点开启。

## 6. 复核

复核者：Codex 主会话（非作者）。

结论：通过

独立核对 arXiv 两轮日期与目标 332／65／222、所有 32 项的原文条件和版本边界。o1 的官方声明与 API 发行日志都落在北京时间 09-13，AIME Appendix A 分开 preview 与当时未发布 o1 的单样本、cons@64 与另一条重排结果。复查了八个重要修订的相邻版，保留 StyleCrafter S6–S7、LLM4VG ActivityNet Table 7、Beehive 新固定管线对照、CFG++ 的 Lightning 6 NFE、AIC 真机 Table 3、ViT 离线成本、BenchBench 参照与检索/关键帧消融。确认没有从历史弱隔离说明或日目录缺口外推。

对范围外和不重列项按来源/理由抽核：R562 明示撤回，R487 同栈式执行，R523 仅 SMC 术语增补，N22/N124 防御结论限制，N154 通用介质证据未建立 LLM 时延，另核 Anthropic 原目录、Google Compare Mode 及 Seed-Music 原榜。宽目录其余明确无关项未逐项回读。CogVideo 次日在同 SHA 取得发布 PR；本窗仍保必要日期缺口。

Ch49 重新回读 exact v1 Eqs.4–8 和工作树写前/后，仅目标平滑段及空行增加，真实激活动态量尺、FC2 在线处理与输入轴和既有段一致。index 保持 `5310537d9e5b5b04ed2c86ec4cd509843ee5edc5`。V3、相对引用与工作树及 index 空白检查均通过。
