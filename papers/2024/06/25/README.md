# Daily Research — 2024-06-25

**规范：** V3
**窗口：** 2024-06-24 ～ 2024-06-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:17:59+08:00

## 1. 结论

官方 Monday 原榜三栏 359 / 52 / 238，共 649 个去重身份。完成 87 个候选家族的本窗审阅，深入 33、标准 54。其中原榜首次论文 71、重要替换 14、工程 2。MoA 将长窗稀疏预算分到各头及长度规则，HLQ 将输入梯度与权重梯度的近似分开。已分别写入 Ch45 和 Ch28，保稀疏执行布局、短/极低密度反例和训练时的位宽、状态驻留、真实费用约束。GLM-4 的可选注意力分派、PE-Rank 的候选压缩和 LongRAG 的检索粒度则在报告保版本或测量条件。全部候选及书稿已通过独立复核。外部来源的历史缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News 同期原回放](https://web.archive.org/web/20240624125323id_/https://openai.com/news/)、[Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、API 日历及 PyPI 首文件。 | 受阻 | News 仅证当期可见，所见旧 Apple 合作无新工件，SDK 无窗内首文件；同期完整 Research 日目录未复原。 |
| SRC-ANTHROPIC | [News 前档](https://web.archive.org/web/20240622134810id_/https://www.anthropic.com/news)与[后档](https://web.archive.org/web/20240624230441id_/https://www.anthropic.com/news)、[Research](https://www.anthropic.com/research)、API 日历与官方 Python 文件。 | 受阻 | Sonnet 3.5 依上一公开角色，临近两档与包未见本日独立增量，旧整日研究目录未见。 |
| SRC-GOOGLE-AI | [Google Research 六月](https://research.google/blog/2024/06/)、[DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)及博客近页、Gemini/Vertex 日历。[ICAL 当日作者原页](https://web.archive.org/web/20240624053208id_/https://ical-learning.github.io/)与 N14 合并。 | 受阻 | 可证技术稿和作者公开日期，旧 Research/DeepMind 全日清单缺失。已停的具名 OpenReview 身份不访问。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[工程月档](https://engineering.fb.com/2024/06/)、[Cookbook #570](https://github.com/meta-llama/llama-cookbook/pull/570)的真实公开 PR 及固定差分，Llama3/Cookbook `main` 按 UTC 邻界切分。 | 受阻 | #570 仅当窗先公开示例差分；[工程故障诊断](https://engineering.fb.com/2024/06/24/data-infrastructure/leveraging-ai-for-efficient-incident-response/)的确定时钟属次窗。FAIR 同期完整目录未复原。 |
| SRC-QWEN | [官方 Blog p7](https://qwenlm.github.io/page/7/)与相邻页，历史 Qwen main、Qwen-VL master 的实际日界页。 | 已检查 | 可读入口无本日候选；只覆盖明示文章和查询分支。 |
| SRC-DEEPSEEK | [机构页](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、V2/LLM/Coder-V2 `main`、已知 V2/Chat 公开模型页。 | 受阻 | 有限分支回包无本窗对象。API 日历由 06-14 至 06-28，未恢复组织当时研究目录。 |
| SRC-MOONSHOT | [Kimi 日历](https://platform.kimi.com/blog/posts/changelog)、[旧 Blog](https://platform.kimi.com/blog)和正常 Cookbook master 近界。 | 受阻 | 记录近邻 05-29 至 06-28，固定查询未见目标日具名条；完整旧研究日切片未得。 |
| SRC-TENCENT-HUNYUAN | 按用户决定停止整个来源与已识别同身份。 | 受阻 | 未访问。收到明确恢复范围或获准材料后才定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[Release](https://docs.z.ai/release-notes/new-released)、GLM-4/GLM-4V、ChatGLM3、CogVLM/CogVLM2/CogVideo 历史切片，GLM public Push 和 [HF #51](https://huggingface.co/zai-org/glm-4-9b-chat/discussions/51)。 | 受阻 | FlashAttention 路径及旧工具模板角色实证；有限分支之外的同期论文目录缺失。 |
| SRC-BYTEDANCE-SEED | [Seed 研究](https://seed.bytedance.com/en/research)、[论文列表](https://seed.bytedance.com/en/public_papers)与实际 2024 API 论文 19+18+10、技术页 2+0。 | 受阻 | 总数 52/31 中 5/29 未返回。北京时间可读邻界 06-19、07-10，局部空不能替整日。 |
| SRC-BAIDU-ERNIE | [历史 API 6 月](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年6月)、[文心](https://ernie.baidu.com/blog/zh/)、ERNIE develop/release/v1.5 及 qianfan、erniebot 包。 | 受阻 | 当日日志新增角色 API 和 `baseModel` 反馈。旧接口文档两链接现均转目录，无精确响应可验证；两个 SDK 及固定分支无窗内新增，旧全日研究目录缺。 |
| SRC-XIAOMI-MIMO | [作者站](https://mimo.xiaomi.com/)与[早期论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 已能确定的初代公开研究在 2025 年，晚于本窗。 |
| SRC-MINIMAX | [中文 p9](https://www.minimax.io/api/news?page=9&locale=zh)与[英文 p9](https://www.minimax.io/api/news?page=9&locale=en)及 p8/p10、[技术博客](https://www.minimax.io/blog)。 | 受阻 | 两种 p9 各 5 且终止，p10 空。可读最早由字段换算为 UTC 2024-10-23 和 2025-02-09，北京日分别 10-23、02-10；缺本日研究原档。 |
| SRC-ARXIV | [旧榜临界](https://web.archive.org/web/20240624010252id_/https://arxiv.org/list/cs/new)、[首份 Monday](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new)与[末份](https://web.archive.org/web/20240624155634id_/https://arxiv.org/list/cs/new)。查三栏与 DataCite/OAI 本日记录。 | 已检查 | 实际新 359/52/238，649 唯一身份。DOI 789，榜内 409 个 New/Cross 可配，380 榜外 DOI 按主题核验。OAI 371 为日元数据角色，不回填发布日期。 |
| 表外：[ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/file/36d13b71487b29965a2d3f5fcc109afc-Paper-Conference.pdf) | 由 N229 自述 ICLR 已发表触发，只比对既有 Behaviour Distillation 主体与论文的 HaDES 角色。 | 已检查 | 五月 ICLR 已公开同核，后到 arXiv 不重复。 |
| 表外：[ISCA 2024 官方议程](https://iscaconf.org/isca2024/program/index.php) | N4 PreSto 由作者预印本的会议说明触发，仅核同名公开议程和作者机构书目。 | 已检查 | 06-29 后的会议时段和本文本日 arXiv 公开角色各自归属，不据会期更改论文日期。 |

[来源证据和实际停点](../_sources/daily-20240625/SOURCE_EVIDENCE.md)及[原榜编号、精确版本和日期依据](../_sources/daily-20240625/PAPER_NOTES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PreSto: An In-Storage Data Preprocessing System for Training Recommendation Models（筛选在存储侧完成的数据准备算子）](https://arxiv.org/html/2406.14571v1) | 2024-06-24 | 筛选在存储侧完成的数据准备算子；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [CMDS: Cross-layer Dataflow Optimization for DNN Accelerators Exploiting Multi-bank Memories（在层间布局与多存储 bank 之间联合选 dataflow）](https://arxiv.org/html/2406.14574v1) | 2024-06-24 | 在层间布局与多存储 bank 之间联合选 dataflow；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [ICAL: Continual Learning of Multimodal Agents by Transforming Trajectories into Actionable Insights（把带噪示例修订成可检索的多模态轨迹）](https://arxiv.org/html/2406.14596v1) | 2024-06-24 | 把带噪示例修订成可检索的多模态轨迹；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Can LLMs Learn by Teaching? A Preliminary Study（比较学生反馈做选答、教师再训练和重复训练）](https://arxiv.org/html/2406.14629v1) | 2024-06-24 | 比较学生反馈做选答、教师再训练和重复训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Holistic Evaluation for Interleaved Text-and-Image Generation（把交错图文输出按五类感知与帮助度分别核）](https://arxiv.org/html/2406.14643v1) | 2024-06-24 | 把交错图文输出按五类感知与帮助度分别核；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Advantage Alignment Algorithms（把双方优势的符号对齐纳入多智能体更新）](https://arxiv.org/html/2406.14662v1) | 2024-06-24 | 把双方优势的符号对齐纳入多智能体更新；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Exploring Design Choices for Building Language-Specific LLMs（分开词表扩展的 token 效率与跨语言适配质量）](https://arxiv.org/html/2406.14670v1) | 2024-06-24 | 分开词表扩展的 token 效率与跨语言适配质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Insights into LLM Long-Context Failures: When Transformers Know but Don't Tell（把可探测的证据位置与答案实际利用分开）](https://arxiv.org/html/2406.14673v1) | 2024-06-24 | 把可探测的证据位置与答案实际利用分开；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [A Contrastive Learning Approach to Mitigate Bias in Speech Models（分别对任务、语音子群和子群错误施加对比项）](https://arxiv.org/html/2406.14686v1) | 2024-06-24 | 分别对任务、语音子群和子群错误施加对比项；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Speech Prefix-Tuning with RNNT Loss for Improving LLM Predictions（以 RNNT 对齐监督训练语音前缀而保原在线解码）](https://arxiv.org/html/2406.14701v1) | 2024-06-24 | 以 RNNT 对齐监督训练语音前缀而保原在线解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Factual Dialogue Summarization via Learning from Large Language Models（对同一对话成对监督正确与失实摘要）](https://arxiv.org/html/2406.14709v1) | 2024-06-24 | 对同一对话成对监督正确与失实摘要；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [跨语知识聚合要分别衡量检测、翻译和搜索成本](https://arxiv.org/html/2406.14721v1) | 2024-06-24 | 跨语知识聚合要分别衡量检测、翻译和搜索成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Does GPT Really Get It? A Hierarchical Scale to Quantify Human vs AI's Understanding of Algorithms（把算法回答、解释和泛化按同一分级协议核）](https://arxiv.org/html/2406.14722v1) | 2024-06-24 | 把算法回答、解释和泛化按同一分级协议核；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [可透视和明确识别措辞会改变同题回答](https://arxiv.org/html/2406.14737v1) | 2024-06-24 | 可透视和明确识别措辞会改变同题回答。2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [Learning to Retrieve Iteratively for In-Context Learning（让下一批 in-context 示例依赖已有检索结果）](https://arxiv.org/html/2406.14739v1) | 2024-06-24 | 让下一批 in-context 示例依赖已有检索结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [An Adapter-Based Unified Model for Multiple Spoken Language Processing Tasks（对照同一语音骨干中不同任务 adapter 的参数与表现）](https://arxiv.org/html/2406.14747v1) | 2024-06-24 | 对照同一语音骨干中不同任务 adapter 的参数与表现；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Regularized Distribution Matching Distillation for One-step Unpaired Image-to-Image Translation（在一步无配对生成中明确运输代价和边缘分布的取舍）](https://arxiv.org/html/2406.14762v1) | 2024-06-24 | 在一步无配对生成中明确运输代价和边缘分布的取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RE-AdaptIR: Improving Information Retrieval through Reverse Engineered Adaptation（将检索训练中的后期适配贡献与新语料更新分开）](https://arxiv.org/html/2406.14764v1) | 2024-06-24 | 将检索训练中的后期适配贡献与新语料更新分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Evaluating Numerical Reasoning in Text-to-Image Models（把精确计数、约数和数量关系分开测生成图）](https://arxiv.org/html/2406.14774v1) | 2024-06-24 | 把精确计数、约数和数量关系分开测生成图；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Exploring DRAM Cache Prefetching for Pooled Memory（用负载队列隔离 pooled memory 预取与直接读带宽）](https://arxiv.org/html/2406.14778v1) | 2024-06-24 | 用负载队列隔离 pooled memory 预取与直接读带宽；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Understanding Finetuning for Factual Knowledge Extraction（用固定训练协议观测已知事实显著性如何影响提取）](https://arxiv.org/html/2406.14785v1) | 2024-06-24 | 用固定训练协议观测已知事实显著性如何影响提取；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [MU-Bench: A Multitask Multimodal Benchmark for Machine Unlearning（分开目标遗忘、保留质量与额外更新预算）](https://arxiv.org/html/2406.14796v1) | 2024-06-24 | 分开目标遗忘、保留质量与额外更新预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Is this a bad table? A Closer Look at the Evaluation of Table Generation from Text（把表转为可比陈述分别测正确性和完整性）](https://arxiv.org/html/2406.14829v1) | 2024-06-24 | 把表转为可比陈述分别测正确性和完整性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Efficient Continual Pre-training by Mitigating the Stability Gap（在持续预训中分辨短期性能跌落和长期遗忘）](https://arxiv.org/html/2406.14833v1) | 2024-06-24 | 在持续预训中分辨短期性能跌落和长期遗忘；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Leveraging Passage Embeddings for Efficient Listwise Reranking with Large Language Models（把每个 passage 压成一个输入向量并约束候选输出）](https://arxiv.org/html/2406.14848v1) | 2024-06-24 | 把每个 passage 压成一个输入向量并约束候选输出；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Is A Picture Worth A Thousand Words? Delving Into Spatial Reasoning for Vision Language Models（对同一空间题分开文字、图形和冗余输入）](https://arxiv.org/html/2406.14852v1) | 2024-06-24 | 对同一空间题分开文字、图形和冗余输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PEANO-ViT: Power-Efficient Approximations of Non-Linearities in Vision Transformers（优先在定点硬件上替换非线性算子并回归数值误差）](https://arxiv.org/html/2406.14854v1) | 2024-06-24 | 优先在定点硬件上替换非线性算子并回归数值误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [可控 latent 干预和视觉复述各需独立真值](https://arxiv.org/html/2406.14862v1) | 2024-06-24 | 可控 latent 干预和视觉复述各需独立真值。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DistiLRR: Transferring Code Repair for Low-Resource Programming Languages（区分普通代码修复的测试反馈和理由生成）](https://arxiv.org/html/2406.14867v1) | 2024-06-24 | 区分普通代码修复的测试反馈和理由生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Direct Multi-Turn Preference Optimization for Language Agents（用整轨迹状态动作占用约束推导多轮偏好目标）](https://arxiv.org/html/2406.14868v1) | 2024-06-24 | 用整轨迹状态动作占用约束推导多轮偏好目标；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [FlowBench: Revisiting and Benchmarking Workflow-Guided Planning for LLM-based Agents（分开工作流格式、候选行动与完整步骤是否完成）](https://arxiv.org/html/2406.14884v1) | 2024-06-24 | 分开工作流格式、候选行动与完整步骤是否完成；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [InterBiasing: Boost Unseen Word Recognition through Biasing Intermediate Predictions（在 CTC 中间预测中分别测罕见词召回与普通词损失）](https://arxiv.org/html/2406.14890v1) | 2024-06-24 | 在 CTC 中间预测中分别测罕见词召回与普通词损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Generate-then-Ground in Retrieval-Augmented Generation for Multi-hop Question Answering（先生成答案假设，再按检索证据逐项核实）](https://arxiv.org/html/2406.14891v1) | 2024-06-24 | 先生成答案假设，再按检索证据逐项核实；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [推荐解码的长度分母会奖励几乎必然的 token](https://arxiv.org/html/2406.14900v1) | 2024-06-24 | 推荐解码的长度分母会奖励几乎必然的 token。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoA: Mixture of Sparse Attention for Automatic Large Language Model Compression（在多长度密度预算下为层内各头搜索窗口规则）](https://arxiv.org/html/2406.14909v1) | 2024-06-24 | 在多长度密度预算下为层内各头搜索窗口规则；3 + 3 + 2 = 8 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45 Head-aware Cache](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任) |
| [Autonomous Agents for Collaborative Task under Information Asymmetry（在信息不对称的模拟协作中区分问谁、何时补问及信息是否可见）](https://arxiv.org/html/2406.14928v1) | 2024-06-24 | 在信息不对称的模拟协作中区分问谁、何时补问及信息是否可见；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ICLEval: Evaluating In-Context Learning Ability of Large Language Models（把上下文学习中的精确复制与规则归纳分开）](https://arxiv.org/html/2406.14955v1) | 2024-06-24 | 把上下文学习中的精确复制与规则归纳分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unlocking the Global Synergies in Low-Rank Adapters（固定 adapter 预算再比较动态模块选择和额外 shortcut）](https://arxiv.org/html/2406.14956v1) | 2024-06-24 | 固定 adapter 预算再比较动态模块选择和额外 shortcut；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Optimised Grouped-Query Attention Mechanism for Transformers（以激活相似度选择不等 Q 分组）](https://arxiv.org/html/2406.14963v1) | 2024-06-24 | 以激活相似度选择不等 Q 分组；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Tale of Trust and Accuracy: Base vs. Instruct LLMs in RAG Systems（分开 RAG 评测中的指令模板、证据有无和拒答）](https://arxiv.org/html/2406.14972v1) | 2024-06-24 | 分开 RAG 评测中的指令模板、证据有无和拒答；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Retrieve-Plan-Generation: An Iterative Planning and Answering Framework for Knowledge-Intensive LLM Generation（交替组织证据计划与回答段落以测长文生成）](https://arxiv.org/html/2406.14979v1) | 2024-06-24 | 交替组织证据计划与回答段落以测长文生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [模型下一词概率和显式概率作答要分开读](https://arxiv.org/html/2406.14986v1) | 2024-06-24 | 模型下一词概率和显式概率作答要分开读。2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [Learning Variable Compliance Control From a Few Demonstrations for Bimanual Robot with Haptic Feedback Teleoperation System（把接触任务中的刚度命令同位姿动作分开验）](https://arxiv.org/html/2406.14990v1) | 2024-06-24 | 把接触任务中的刚度命令同位姿动作分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation（用多输入工作簿检查同一张表格指令能否泛化）](https://arxiv.org/html/2406.14991v1) | 2024-06-24 | 用多输入工作簿检查同一张表格指令能否泛化；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A3D: Does Diffusion Dream about 3D Alignment?（在不同文字种子间保留三维几何对齐以测插值）](https://arxiv.org/html/2406.15020v1) | 2024-06-24 | 在不同文字种子间保留三维几何对齐以测插值；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SiT: Symmetry-Invariant Transformers for Generalisation in Reinforcement Learning（用局部与全局图对称信息约束视觉策略表征）](https://arxiv.org/html/2406.15025v1) | 2024-06-24 | 用局部与全局图对称信息约束视觉策略表征；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SVFormer: A Direct Training Spiking Transformer for Efficient Video Action Recognition（分别估算脉冲活动、时序路由与动作识别质量）](https://arxiv.org/html/2406.15034v1) | 2024-06-24 | 分别估算脉冲活动、时序路由与动作识别质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Improving Interpretability and Robustness for the Detection of AI-Generated Images（用固定 CLIP 表征分层检查图像检测跨域失配）](https://arxiv.org/html/2406.15035v1) | 2024-06-24 | 用固定 CLIP 表征分层检查图像检测跨域失配；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [PARIKSHA : A Large-Scale Investigation of Human-LLM Evaluator Agreement on Multilingual and Multi-Cultural Data（分别按语言比较人评与模型评审的一致性）](https://arxiv.org/html/2406.15053v1) | 2024-06-24 | 分别按语言比较人评与模型评审的一致性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GOAL: A Generalist Combinatorial Optimization Agent Learner（用共享策略配合任务接口表示不同组合优化实例）](https://arxiv.org/html/2406.15079v1) | 2024-06-24 | 用共享策略配合任务接口表示不同组合优化实例；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [A Unified Framework for Input Feature Attribution Analysis（按统一扰动条件比较 token 特征与 span 交互解释）](https://arxiv.org/html/2406.15085v1) | 2024-06-24 | 按统一扰动条件比较 token 特征与 span 交互解释；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HLQ: Fast and Efficient Backpropagation via Hadamard Low-rank Quantization（按输入梯度与权重梯度不同误差选择两条反传路径）](https://arxiv.org/html/2406.15102v1) | 2024-06-24 | 按输入梯度与权重梯度不同误差选择两条反传路径；3 + 3 + 2 = 8 | 深入完成 | 整合 `TRAIN-PRETRAINING` [Ch28 前向精确不要求每次反向都稠密](../../../../books/part-04-training-system/28-pretraining.md#前向精确不要求每次反向都稠密) |
| [Embracing Federated Learning: Enabling Weak Client Participation via Partial Model Training（让弱设备按可驻留子网加入异构训练并明确同步边界）](https://arxiv.org/html/2406.15125v1) | 2024-06-24 | 让弱设备按可驻留子网加入异构训练并明确同步边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [KalMamba: Towards Efficient Probabilistic State Space Models for RL under Uncertainty（把可并行的确定性状态预测与概率滤波后验分开）](https://arxiv.org/html/2406.15131v1) | 2024-06-24 | 把可并行的确定性状态预测与概率滤波后验分开；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Younger: The First Dataset for Artificial Intelligence-Generated Neural Network Architecture（以统一算子图比较实际模型架构生成的结构约束）](https://arxiv.org/html/2406.15132v1) | 2024-06-24 | 以统一算子图比较实际模型架构生成的结构约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Hybrid Alignment Training for Large Language Models（交替执行指令与偏好监督并核目标冲突）](https://arxiv.org/html/2406.15178v1) | 2024-06-24 | 交替执行指令与偏好监督并核目标冲突；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [UDA: A Benchmark Suite for Retrieval Augmented Generation in Real-world Document Analysis（把原始文档解析质量与已索引后的证据利用分开）](https://arxiv.org/html/2406.15187v1) | 2024-06-24 | 把原始文档解析质量与已索引后的证据利用分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Reward Steering with Evolutionary Heuristics for Decoding-time Alignment（在生成阶段调度候选分支和奖励评估预算）](https://arxiv.org/html/2406.15193v1) | 2024-06-24 | 在生成阶段调度候选分支和奖励评估预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Unsupervised Extraction of Dialogue Policies from Conversations（把口语对话抽取的意图和有向策略图分别验）](https://arxiv.org/html/2406.15214v1) | 2024-06-24 | 把口语对话抽取的意图和有向策略图分别验；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Large Batch Analysis for Adagrad Under Anisotropic Smoothness（在坐标尺度不一致条件下分析大批 Adagrad）](https://arxiv.org/html/2406.15244v1) | 2024-06-24 | 在坐标尺度不一致条件下分析大批 Adagrad；3 + 2 + 2 = 7 | 深入完成 | 仅报告 |
| [Unsupervised Morphological Tree Tokenizer（对词的字符层次编码后按词表自顶向下断词）](https://arxiv.org/html/2406.15245v1) | 2024-06-24 | 对词的字符层次编码后按词表自顶向下断词；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MantisScore: Building Automatic Metrics to Simulate Fine-grained Human Feedback for Video Generation（以分项人评监督检验视频评价模型的相关性）](https://arxiv.org/html/2406.15252v1) | 2024-06-24 | 以分项人评监督检验视频评价模型的相关性；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Towards Fine-Grained Citation Evaluation in Generated Text: A Comparative Analysis of Faithfulness Metrics（把部分引文支持独立于全支持和不支持评估）](https://arxiv.org/html/2406.15264v1) | 2024-06-24 | 把部分引文支持独立于全支持和不支持评估；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Cognitive Map for Language Models: Optimal Planning via Verbally Representing the World Model（用可读环境图在受控任务区分到达率和最短路径）](https://arxiv.org/html/2406.15275v1) | 2024-06-24 | 用可读环境图在受控任务区分到达率和最短路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning Object Compliance via Young's Modulus from Single Grasps with Camera-Based Tactile Sensors（把示教台架中的触觉估计和材料参数真值误差分开）](https://arxiv.org/html/2406.15304v1) | 2024-06-24 | 把示教台架中的触觉估计和材料参数真值误差分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongRAG: Enhancing Retrieval-Augmented Generation with Long-context LLMs（用粗粒度索引把更多证据筛选转给长上下文 reader）](https://arxiv.org/html/2406.15319v1) | 2024-06-24 | 用粗粒度索引把更多证据筛选转给长上下文 reader；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Bug In the Code Stack: Can LLMs Find Bugs in Large Python Code Stacks（用普通语法缺陷区分长代码中的定位与泛文本找针）](https://arxiv.org/html/2406.15325v1) | 2024-06-24 | 用普通语法缺陷区分长代码中的定位与泛文本找针；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Gradient-Mask Tuning Elevates the Upper Limits of LLM Performance（用当轮梯度选择更新支集并保留实际反传成本）](https://arxiv.org/html/2406.15330v1) | 2024-06-24 | 用当轮梯度选择更新支集并保留实际反传成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GeoLRM: Geometry-Aware Large Reconstruction Model for High-Quality 3D Gaussian Generation（先提稀疏三维锚点再跨视角聚合局部纹理）](https://arxiv.org/html/2406.15333v1) | 2024-06-24 | 先提稀疏三维锚点再跨视角聚合局部纹理；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Multimodal Task Vectors Enable Many-Shot Multimodal In-Context Learning（用离线头激活摘要替代部分显式多模态示例）](https://arxiv.org/html/2406.15334v1) | 2024-06-24 | 用离线头激活摘要替代部分显式多模态示例；2 + 3 + 2 = 7 | 深入完成 | 仅报告 |
| [Image Conductor: Precision Control for Interactive Video Synthesis（分别用相机和普通物体轨迹监督视频生成）](https://arxiv.org/html/2406.15339v1) | 2024-06-24 | 分别用相机和普通物体轨迹监督视频生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Optimization Techniques for Unsupervised Complex Table Reasoning via Self-Training Framework v2（以未标注目标表上的自训练迭代修正合成样本偏差）](https://arxiv.org/html/2212.10097v2) | 2024-06-24 | 以未标注目标表上的自训练迭代修正合成样本偏差；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [不确定性修订补跨分布判断与已知答题反退](https://arxiv.org/html/2305.13712v2) | 2024-06-24 | 不确定性修订补跨分布判断与已知答题反退。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Directly Fine-Tuning Diffusion Models on Differentiable Rewards v2（补反传步数与裁剪预算的图像偏好优化对照）](https://arxiv.org/html/2309.17400v2) | 2024-06-24 | 补反传步数与裁剪预算的图像偏好优化对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Jellyfish: A Large Language Model for Data Preprocessing v5（补同一数据准备任务的 8B 基座与监督解释分项）](https://arxiv.org/html/2312.01678v5) | 2024-06-24 | 补同一数据准备任务的 8B 基座与监督解释分项；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [LLMs learn governing principles of dynamical systems, revealing an in-context neural scaling law v2（新增噪声动力学的 AR 与神经 AR 统计对照）](https://arxiv.org/html/2402.00795v2) | 2024-06-24 | 新增噪声动力学的 AR 与神经 AR 统计对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [推理路径修订补两种基座和两项普通任务](https://arxiv.org/html/2402.03268v3) | 2024-06-24 | 推理路径修订补两种基座和两项普通任务。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ApiQ: Finetuning of 2-Bit Quantized Large Language Model v3（从逐线性层初始化增加整 Transformer 块的激活重构）](https://arxiv.org/html/2402.05147v3) | 2024-06-24 | 从逐线性层初始化增加整 Transformer 块的激活重构；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Any-Precision LLM: Low-Cost Deployment of Multiple, Different-Sized LLMs v4（补渐增位宽的分项准备时间及 GEMM 形状对照）](https://arxiv.org/html/2402.10517v4) | 2024-06-24 | 补渐增位宽的分项准备时间及 GEMM 形状对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Can LLMs Reason with Rules? Logic Scaffolding for Stress-Testing and Improving LLMs v3（增加规则过滤前后的人评留存与正确性检查）](https://arxiv.org/html/2402.11442v3) | 2024-06-24 | 增加规则过滤前后的人评留存与正确性检查；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TEaR: Improving LLM-based Machine Translation with Systematic Self-Refinement v3（按少样本与迭代次数补同协议翻译对照）](https://arxiv.org/html/2402.16379v3) | 2024-06-24 | 按少样本与迭代次数补同协议翻译对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CORM: Cache Optimization with Recent Message for Large Language Model Inference v2（补 GQA 中共享 KV 的淘汰合并与分任务损失）](https://arxiv.org/html/2404.15949v2) | 2024-06-24 | 补 GQA 中共享 KV 的淘汰合并与分任务损失；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Part-aware Shape Generation with Latent 3D Diffusion of Neural Voxel Fields v3（补文本条件三维形状与几何/局部纹理评价）](https://arxiv.org/html/2405.00998v3) | 2024-06-24 | 补文本条件三维形状与几何/局部纹理评价；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Efficient Data Generation for Source-grounded Information-seeking Dialogs: A Use Case for Meeting Transcripts v2（补同骨干在不同数据构建下的会议证据对照）](https://arxiv.org/html/2405.01121v2) | 2024-06-24 | 补同骨干在不同数据构建下的会议证据对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [硬件代理修订补固定设备对照与不确定性校准](https://arxiv.org/html/2405.10299v2) | 2024-06-24 | 硬件代理修订补固定设备对照与不确定性校准。重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GLM-4 公开模型仓加入 FlashAttention 2 路径](https://huggingface.co/zai-org/glm-4-9b-chat/discussions/51) | 2024-06-24 | 拆分 eager、SDPA 和 FlashAttention 2 选择，并保版本化的 mask 边界；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Llama Cookbook #570：RAG 示范统一文档状态与输入上下文](https://github.com/meta-llama/llama-cookbook/pull/570) | 2024-06-24 | 在 notebook 中分离结构化检索对象和给生成器的格式化上下文；1 + 2 + 1 = 4 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [PreSto: An In-Storage Data Preprocessing System for Training Recommendation Models（筛选在存储侧完成的数据准备算子）](https://arxiv.org/html/2406.14571v1)

原榜 N4。§§III-B/C、IV-B/C、V–VI，Figs. 5–7、10–12。把特征生成与归一的热点算子下移 SmartSSD，同训练 worker 的消费速率和 I/O 排队共同预算。只在表格推荐的列式分片和重复数据准备中比较，原型设备测量与产线规模的分析估算分开，不转用到任意文本或多模态训练。 Ch27 已区分 CPU 数据准备与 accelerator 消费。存储卸载收益在推荐表格的算子形状下得到，不推出文本管线的适配。

### [CMDS: Cross-layer Dataflow Optimization for DNN Accelerators Exploiting Multi-bank Memories（在层间布局与多存储 bank 之间联合选 dataflow）](https://arxiv.org/html/2406.14574v1)

原榜 N5。§§IV-A–IV-E、V-A–V-B 与 Figs. 4–6。允许连续层选择不同数据流，以 bank 级地址/交换开销显式比较读写布局和数据搬动。能耗和时延来自论文所选 DNN accelerator 模型与参数对照，不把模拟估计当设备实测，保同布局避免重排的参考路线。 限所测内存模型、调度与网络布局，可复用的重排代价与现有布局机制不冲突，保仿真工作点。

### [ICAL: Continual Learning of Multimodal Agents by Transforming Trajectories into Actionable Insights（把带噪示例修订成可检索的多模态轨迹）](https://arxiv.org/html/2406.14596v1)

原榜 N14。§§3.2–3.4、4.2/4.4–4.7，Figs. 2–3。由模型从演示提出动作优化与状态/子目标注释，人在尝试中纠错，部署取少量历史示例进入提示。家庭模拟训练、原始示例与消融、普通视频预测分别看。人工纠错成本和任务状态与执行动作的关联仍须验，不能将注释本身理解为现实执行许可。 Ch79 已保存从成功、失败后人工修订与专家说明生成经验，并区分归纳和执行。这里保 ICAL 序列抽象与其报告的人力代价和基准范围。

### [Can LLMs Learn by Teaching? A Preliminary Study（比较学生反馈做选答、教师再训练和重复训练）](https://arxiv.org/html/2406.14629v1)

原榜 N18。§§3–5、Fig. 2/Tables 1–2。反馈可用于在相同候选内选解，也可形成后续训练监督。普通数学题中不同学生与教师自证对照分开，采样候选数、反馈正确性与训练轮次均计费；局部增量不证明任意教师能自行持续改善。

### [Holistic Evaluation for Interleaved Text-and-Image Generation（把交错图文输出按五类感知与帮助度分别核）](https://arxiv.org/html/2406.14643v1)

原榜 N22。§§3–5、Tables 1–4。允许输入输出不固定先图或先文，同一组比较分别评文字、视觉感知、图序一致性、图文一致性和帮助度。只有指定人工评分与 GPT-4o 评价条件的相关性证据，开放式新任务、长期事实一致性和人群偏好仍需独立测试。

### [Advantage Alignment Algorithms（把双方优势的符号对齐纳入多智能体更新）](https://arxiv.org/html/2406.14662v1)

原榜 N29。§§3–5 与 Table 1/Figs. 1–3。在博弈策略梯度拆出双边优势交互，结合折扣和合作状态评估不同更新方向；对已有 opponent-shaping 的归并依其估计与推导假设。局部矩阵与连续模拟的平均回报、样本费和可测对方状态分开，只取玩具协作范围。 双边优势项来自其可观察策略与博弈模型，保非通用训练工作点。

### [Exploring Design Choices for Building Language-Specific LLMs（分开词表扩展的 token 效率与跨语言适配质量）](https://arxiv.org/html/2406.14670v1)

原榜 N32。§§3–5、Fig. 2/Tables 1–3。同目标语言的不同底座扩词并继续训练，比较平均序列长度、任务正确率和输出长度。初始化时领先并不保证完成适配领先，存在不同语种和任务的反向切片；少 token 不能替代真实运行成本。

### [Insights into LLM Long-Context Failures: When Transformers Know but Don't Tell（把可探测的证据位置与答案实际利用分开）](https://arxiv.org/html/2406.14673v1)

原榜 N33。§§3–4、Figs. 1–5。用 key-value 和多文档问答构造位置变化，分别测逐层位置探针、峰值层和生成准确率。单独训练的探针仍能识别部分模型答错时的目标位置；层序与最终正确率共变是诊断，非证明定位导致作答。限固定窗口与任务。 原探测器提供相关性测点，不能独立判定内部机制，留报告和同协议反例。

### [A Contrastive Learning Approach to Mitigate Bias in Speech Models（分别对任务、语音子群和子群错误施加对比项）](https://arxiv.org/html/2406.14686v1)

原榜 N38。§§2–4、Tables 1–2。子群先由数据表示构造，后按声学任务、子群内相似度及错误各赋监督。语音意图 FSC/ITALIC 三次运行及去项对照保子群定义和人口差别，不将基准最差组的改善外推为部署公平。

### [Speech Prefix-Tuning with RNNT Loss for Improving LLM Predictions（以 RNNT 对齐监督训练语音前缀而保原在线解码）](https://arxiv.org/html/2406.14701v1)

原榜 N44。§§2.1–2.6、3–4，Figs. 1–2/Tables 2–3。把 LLM 的语音输出交 RNNT 训练头，梯度更新语音编码与词前缀映射，部署仍走原 PrefixLM 文本生成。按冻结或微调语言主干、语言 ID 软提示、词错率各分项比较，测量限原十种语言及语音模型。

### [Factual Dialogue Summarization via Learning from Large Language Models（对同一对话成对监督正确与失实摘要）](https://arxiv.org/html/2406.14709v1)

原榜 N47。§§3.1–3.2、4–5，Figs. 1–2/Tables 2–3。教师生成事实性正反摘要作配对及对比训练的监督，保小模型和各数据对照。默认评估器间结果不同，指标和允许发送数据的策略是独立问题，不用作者生成训练数据证明事实全对。

### [跨语知识聚合要分别衡量检测、翻译和搜索成本](https://arxiv.org/html/2406.14721v1)

[原榜 N53](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item53)。§§3.2–3.5、4.2–4.3，Tables 2–6/Fig.7。先判目标查询在原语言的信号，再选择其它语言补取，再对照择一或合并回答。跨语言质量、检测误差和额外请求时间分开。五个数据集、特定翻译、训练标签和机器判分下部分 AlignBench 指标退步，仅采用受测组合。 仅报告。

### [Does GPT Really Get It? A Hierarchical Scale to Quantify Human vs AI's Understanding of Algorithms（把算法回答、解释和泛化按同一分级协议核）](https://arxiv.org/html/2406.14722v1)

原榜 N54。§§2–4、Figs. 1–5。安排两种算法、随机题组与受试人群分别比较多级表现；平均分和模型逐题离散分布保留，受试者先验、随机题采样及自报理解不可完全匹配，不将分数视为内部理解的因果证据。

### [可透视和明确识别措辞会改变同题回答](https://arxiv.org/html/2406.14737v1)

[原榜 N63](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item63)。§§2–5，Fig.1/Table 1。用普通透明容器任务分开说明可透视、看到及识别。在限定两个模型的测试中，仅强调透明的组仍约两成，明确识别后 Table 1 为 GPT-4 89.64%、GPT-3.5 54.28%。正文的概数不能替代精确表。比较只支持提示条件和正确率的变化，不足以识别心智理论。 仅报告。

### [Learning to Retrieve Iteratively for In-Context Learning（让下一批 in-context 示例依赖已有检索结果）](https://arxiv.org/html/2406.14739v1)

原榜 N64。§§2–4、5–6，Figs. 1–4/Table 1。迭代检索从当前样本和先前示例共同条件化下一条，以分层采样构建训练池。保与一次检索在示例数内比较、逐轮搜索费用与语义解析表现，不能把局部 API 目标当通用工作流。

### [An Adapter-Based Unified Model for Multiple Spoken Language Processing Tasks（对照同一语音骨干中不同任务 adapter 的参数与表现）](https://arxiv.org/html/2406.14747v1)

原榜 N71。§§3–5，Fig. 1/Tables 1–3。以统一语音编码解码骨干比较任务专用 adapter、不同层型和多任务路径。按 SUPERB 任务分项和新增可训练参数核成本，不能把一份总模型规模直接映射每次运行或未测任务的质量。

### [Regularized Distribution Matching Distillation for One-step Unpaired Image-to-Image Translation（在一步无配对生成中明确运输代价和边缘分布的取舍）](https://arxiv.org/html/2406.14762v1)

原榜 N79。§§3.1–3.2、5，Figs. 2–5。以运输代价在蒸馏目标中约束输入输出对应，同时保匹配目标分布；玩具与自然图的保持量、画质和采样次数分别比较，所试度量及强度不能给任意语义不变保证。

### [RE-AdaptIR: Improving Information Retrieval through Reverse Engineered Adaptation（将检索训练中的后期适配贡献与新语料更新分开）](https://arxiv.org/html/2406.14764v1)

原榜 N81。§§3–4、Fig. 1/Tables 1–3。分出基座到已有检索模型的参数差，再加入在目标语料学得的更新并消融是否保留原监督文档。MS-MARCO/BEIR 的 nDCG 和 corpus 规模副作用不是在任意私有域可逆恢复知识。

### [Evaluating Numerical Reasoning in Text-to-Image Models（把精确计数、约数和数量关系分开测生成图）](https://arxiv.org/html/2406.14774v1)

原榜 N86。§§3–5、Tables 1–2/Figs. 2–3。人标分别核计数及数量关系任务，逐题模板与零对象条件不和主观感知混为一类；文本合成对象与几种发生器的比较只能诊断所测数量范围。

### [Exploring DRAM Cache Prefetching for Pooled Memory（用负载队列隔离 pooled memory 预取与直接读带宽）](https://arxiv.org/html/2406.14778v1)

原榜 N88。§§III–V 和 Figs. 2–4。将需求和预取请求分别排队，并据观察带宽切换积极程度。固定模型、分页和互联的系统仿真显示两者竞争边界，仅报告该缓存/带宽时序，不能当作 LLM 在线互联的实测处置。

### [Understanding Finetuning for Factual Knowledge Extraction（用固定训练协议观测已知事实显著性如何影响提取）](https://arxiv.org/html/2406.14785v1)

原榜 N94。§§3–5，Figs. 1–3/Tables 1–2。控制样本后，微调较少出现事实与高频事实可能表现不同，比较模型对主题 token 的注意与合成正控。频次或注意力均为作者代理，不能据探针证明任意事实曾在训练集中或直接因果归因。 保持语料暴露、参数和事实协议的约束，当前诊断不足以新增通用微调规则。

### [MU-Bench: A Multitask Multimodal Benchmark for Machine Unlearning（分开目标遗忘、保留质量与额外更新预算）](https://arxiv.org/html/2406.14796v1)

原榜 N99。§§2–4、Tables 1–2/Figs. 2–3。对同一多模态任务定删除子集、保留子集和独立评价，并读判别和生成的不同度量。仅取常规聚合，性能变差或拒答本身无法认证彻底删除，比较仍受访问数据及再训练假设限制。

### [Is this a bad table? A Closer Look at the Evaluation of Table Generation from Text（把表转为可比陈述分别测正确性和完整性）](https://arxiv.org/html/2406.14829v1)

原榜 N112。§§2–5、Fig. 1/Tables 2–3。把参考表与生成表转换为陈述后双向核覆盖，分别报告正确和遗漏。参考事实、展平与评估模型错误各有来源；固定表语料/人标上建立相关，不等通用表格解析质量。

### [Efficient Continual Pre-training by Mitigating the Stability Gap（在持续预训中分辨短期性能跌落和长期遗忘）](https://arxiv.org/html/2406.14833v1)

原榜 N115。§§3–5、Figs. 1–4/Table 1。对同系 checkpoint 记录切换后跌落及恢复，比较重复小而精选的数据和一遍大数据，并用更接近先前分布的混合控制。质量、样本选择和步数共同改变结果，限作者基座与一般任务的受限测量，不作领域应用建议。 训练人口和混合数据规模同时变化，只采用论文相关的对照诊断。

### [Leveraging Passage Embeddings for Efficient Listwise Reranking with Large Language Models（把每个 passage 压成一个输入向量并约束候选输出）](https://arxiv.org/html/2406.14848v1)

原榜 N123。§§2.1–2.3、4.1–4.3，Figs. 1–3/Tables 1–2。同查询把候选向量作为模型输入，生成阶段只在仍可选择的候选内评分，以学习排序损失适配。候选提供的原文信息、编码和训练、在线 prefill/decode 各有开销；排序效果限所试检索器及候选人群，不把召回失败归给压缩模块。 此处保特定候选嵌入与解码协议的完整取舍，不当作对现有 RAG 选择的统一裁决。

### [Is A Picture Worth A Thousand Words? Delving Into Spatial Reasoning for Vision Language Models（对同一空间题分开文字、图形和冗余输入）](https://arxiv.org/html/2406.14852v1)

原榜 N124。§§3–5、Figs. 1–5。固定地图、棋格和迷宫世界分别改变信息模态并核答案，图像不总提供额外收益，图文冗余和模型系列各自影响。只保受控台架的空间证据，不说明视觉模型已能在实体空间可靠规划。

### [PEANO-ViT: Power-Efficient Approximations of Non-Linearities in Vision Transformers（优先在定点硬件上替换非线性算子并回归数值误差）](https://arxiv.org/html/2406.14854v1)

原榜 N125。Figs. 1–2、Tables 1、3。将归一化及激活等非线性映射为适配 FPGA 的近似操作并复核 DeiT 误差，同时保原电路资源和替换组合。面积、周期和近似质量受目标形状和精度限制，不支持作为任意 Transformer 的通用替换。

### [可控 latent 干预和视觉复述各需独立真值](https://arxiv.org/html/2406.14862v1)

[原榜 N130](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item130)。§§4.2–4.4、5.2–5.3，Fig.2/Tables 2–6。按预设因素分解、组合和条件改变 latent，以有限合成 dSprites／Shapes 的可辨因素为对照。VLM 对同一次生成的解释和问答一致分别与普通图像对照。使用同一评判器、所知因素及合成支持限制解释结论，不能把复述一致当潜变量因果真值。 仅报告。

### [DistiLRR: Transferring Code Repair for Low-Resource Programming Languages（区分普通代码修复的测试反馈和理由生成）](https://arxiv.org/html/2406.14867v1)

原榜 N135。§§3–4，Figs. 1–3/Tables 1–2。样本用普通编程题初稿、运行测试和修复反馈组织，蒸馏后与提示基线在所试语言比较。合理的解释和普通测试是否通过必须分验，仅采非安全缺陷，无部署或漏洞利用路径。

### [Direct Multi-Turn Preference Optimization for Language Agents（用整轨迹状态动作占用约束推导多轮偏好目标）](https://arxiv.org/html/2406.14868v1)

原榜 N136。§§4.1–4.3、5.1–5.4，Figs. 1–2/Tables 2–3。由状态动作占用量取代逐状态策略正则，并按长度处理偏好轨迹的步数差。多步任务与状态访问和环境条件相关，区分 seen/unseen 和带噪数据；仿真任务奖励不给执行权限或在线稳定保证。 推导依赖声明的赔率、状态占用与长度约束，有限 benchmark 不能改变领域权限边界和部署策略。

### [FlowBench: Revisiting and Benchmarking Workflow-Guided Planning for LLM-based Agents（分开工作流格式、候选行动与完整步骤是否完成）](https://arxiv.org/html/2406.14884v1)

原榜 N148。§§3–5、Figs. 1–2/Tables 1–3。同一受控任务比较自然语言、结构化工作流及无提示基线，分开单步选择和多轮状态。样本的任务描述、可读工具和路径判据影响得分；只取正常任务协议，不取自主安全规避或真实调用能力。

### [InterBiasing: Boost Unseen Word Recognition through Biasing Intermediate Predictions（在 CTC 中间预测中分别测罕见词召回与普通词损失）](https://arxiv.org/html/2406.14890v1)

原榜 N151。§§3–4、Fig. 1/Tables 1–2。用合成样本估关键词的识别混淆，再在自条件 CTC 的中层加入受限偏置。不同词表分组的 F1、CER 和独立解码对照共同衡量；增词可能改变普通识别误差，不能外推所有声学场景。

### [Generate-then-Ground in Retrieval-Augmented Generation for Multi-hop Question Answering（先生成答案假设，再按检索证据逐项核实）](https://arxiv.org/html/2406.14891v1)

原榜 N152。§§3–5、Figs. 1–4。把答案假设与 grounding 分开，批量输入候选证据，并比较经蒸馏的判别路径。多跳 QA 中检索召回、生成正确性和证据有效性有不同分母；错误假设可能把真实证据排除，保普通检索基线。

### [推荐解码的长度分母会奖励几乎必然的 token](https://arxiv.org/html/2406.14900v1)

[原榜 N155](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item155)。§§4–7.2，Tables 1–2/Figs.1–3。固定商品词表，分别对长度归一和独立排序组件干预，检查近乎概率一的词项如何影响长度分母，并分开准确率、列表重复和时间。BIGRec 与六个受控集合的结果限该词表和置信校准，不推真实推荐公平或开放式生成。 仅报告。

### [MoA: Mixture of Sparse Attention for Automatic Large Language Model Compression（在多长度密度预算下为层内各头搜索窗口规则）](https://arxiv.org/html/2406.14909v1)

原榜 N160。§§3.2–4.2、6.2–6.4/Fig. 3/Tables 4–5。差额是按头选择基础窗口与长度斜率，离线校准近似候选遮罩代价，在各长度用全头总体预算而非均分。Eq. 4 的遮罩取值与配套文字冲突，保规则语义、不复制其打印公式。25% 同密度消融与 50% 速度预算、batch/显存及具体 sparse kernel 分开，极低密度失配。已整合唯一 owner。

### [Autonomous Agents for Collaborative Task under Information Asymmetry（在信息不对称的模拟协作中区分问谁、何时补问及信息是否可见）](https://arxiv.org/html/2406.14928v1)

原榜 N170。§§2–4、Figs. 2–4。各代理只读开发者定义的本地数据，在受控任务转移请求，比较独立记忆与交流。聚焦合成日程/任务，不推真实隐私授权；召回的证据路径和答对汇总各有指标。

### [ICLEval: Evaluating In-Context Learning Ability of Large Language Models（把上下文学习中的精确复制与规则归纳分开）](https://arxiv.org/html/2406.14955v1)

原榜 N184。§§2–3、Table 2/Figs. 1–3。可控复制和规则学习任务在多个 checkpoint 与模型规模上分测，局部较早出现一项能力不能推所有任务同时形成。材料人口、模板、上下文和预训步数混杂限制归因。

### [Unlocking the Global Synergies in Low-Rank Adapters（固定 adapter 预算再比较动态模块选择和额外 shortcut）](https://arxiv.org/html/2406.14956v1)

原榜 N185。§§2.1–2.3、3.1–3.4，Figs. 1–3/Tables 1–2。用局部代理分配 LoRA 支路，区分训练起点一次选、后续重选和搜索空间放入跨层 shortcut。代理和拓扑同时改动时不能从平均分分离贡献；保同参数分项与重评开销。

### [Optimised Grouped-Query Attention Mechanism for Transformers（以激活相似度选择不等 Q 分组）](https://arxiv.org/html/2406.14963v1)

原榜 N188。§§2–3、Figs. 1–3/Table 1。固定平均组数时，以校准激活相似度选共享 KV 代表和不等头组，与邻近均分对比。06-19 QCQA 用权重代理、同机制域但不同校准信号，此处只保替代代理的现有训练/配置实证，没测通用不等组 kernel。

### [A Tale of Trust and Accuracy: Base vs. Instruct LLMs in RAG Systems（分开 RAG 评测中的指令模板、证据有无和拒答）](https://arxiv.org/html/2406.14972v1)

原榜 N194。§§3–4、Figs. 1–3/Tables 1–2。按同家族底座与指令模型行比较，并单列模板、要求证明、无答案与参数记忆继续作答。局部模型的拒答和准确率有换挡，数据协议不能评真实在线信任或泛化安全。

### [Retrieve-Plan-Generation: An Iterative Planning and Answering Framework for Knowledge-Intensive LLM Generation（交替组织证据计划与回答段落以测长文生成）](https://arxiv.org/html/2406.14979v1)

原榜 N198。§§3.2–3.5、4.1–4.2，Figs. 1–3/Tables 1–2。将计划和回答分成不同训练和消费角色，用段级计划提取部分证据再生成。普通开放问答下仍需检索质量和每段额外调用，不能由计划文本声明可追溯性或生产效率。

### [模型下一词概率和显式概率作答要分开读](https://arxiv.org/html/2406.14986v1)

[原榜 N202](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item202)。§§3–5，Figs.1–5。固定骰子、硬币等有限事件，用受限词表归一后的下一词分布与不同模板下显式概率回答分别比较。基座与对齐版、误差量表与答错率属于不同证据。输出格式、模板与受限域会改变结果，两者的差异不足以断言模型信念或生产置信校准。 仅报告。

### [Learning Variable Compliance Control From a Few Demonstrations for Bimanual Robot with Haptic Feedback Teleoperation System（把接触任务中的刚度命令同位姿动作分开验）](https://arxiv.org/html/2406.14990v1)

原榜 N203。§§III–VI、Figs. 1–6。让演示者在有回馈的正常台架任务标注控制量，模仿模型分别预测位姿与刚度，固定 compliant controller 处理真正接触。仿真与擦拭等测试分开，保接触力限和人为接管，不能凭少量研究试验宣称物理安全。

### [SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation（用多输入工作簿检查同一张表格指令能否泛化）](https://arxiv.org/html/2406.14991v1)

原榜 N204。§§2.1–2.4、3、Figs. 1–3。每道普通表格任务配若干输入版本运行输出比对，区分只成功一个变体和全体成功，注意计算结果与工作簿其他状态。该校验限任务和预期输出，不意味着开放文档或个人资产可自动改写。

### [A3D: Does Diffusion Dream about 3D Alignment?（在不同文字种子间保留三维几何对齐以测插值）](https://arxiv.org/html/2406.15020v1)

原榜 N220。原方法和对照，Figs. 2–5/Table 1。共享生成约束维持对象的可对齐几何，再看跨对象插值及与事后对齐的不同结果。观察限研究图像、对象类别和度量，不能把外观插值视为真实坐标恢复或多视图几何证明。

### [SiT: Symmetry-Invariant Transformers for Generalisation in Reinforcement Learning（用局部与全局图对称信息约束视觉策略表征）](https://arxiv.org/html/2406.15025v1)

原榜 N221。Figs. 1–5/Table 1。对策略输入同时定义 patch 和全局变换，与 CNN/ViT 在不同 Procgen、Mini-grid 测试变换比较。采用声明的变换群和相机布局，测试转移和数据覆盖限定效果，不能推广到一般尺寸和真实环境动力学。

### [SVFormer: A Direct Training Spiking Transformer for Efficient Video Action Recognition（分别估算脉冲活动、时序路由与动作识别质量）](https://arxiv.org/html/2406.15034v1)

原榜 N225。Figs. 1–3/Tables 1–2。直接训练的时空脉冲模型实测分类与噪声退化，以发放率和算子计数解释潜在能耗；由具体硬件运行和未等价的采样量审视结果，不把能耗估算当实测。

### [Improving Interpretability and Robustness for the Detection of AI-Generated Images（用固定 CLIP 表征分层检查图像检测跨域失配）](https://arxiv.org/html/2406.15035v1)

原榜 N226。Fig. 1/Tables 2–4。选取冻结视觉模型的层/头表征并比较残差及分类，在所试生成器留出时测迁移。仅取防守聚合与分布边界，不采用规避路径。分类器对质量、数据来源及训练变化的敏感性仍须独立核。

### [PARIKSHA : A Large-Scale Investigation of Human-LLM Evaluator Agreement on Multilingual and Multi-Cultural Data（分别按语言比较人评与模型评审的一致性）](https://arxiv.org/html/2406.15053v1)

原榜 N236。Figs. 1–3/5 与 Table 1。多语种的成对偏好和直接打分以不同统计量核对，人对人一致性是解释模型评审的参照；本地语言、任务、翻译和评审模型会改变分组，不将总体排序当逐语言一致性保证。

### [GOAL: A Generalist Combinatorial Optimization Agent Learner（用共享策略配合任务接口表示不同组合优化实例）](https://arxiv.org/html/2406.15079v1)

原榜 N249。Figs. 1–4/Tables 1–2。多个普通排程和路径规划环境沿共享注意力模块编码，还须按任务构造输入和可选动作。固定训练问题、放大实例与再适配新任务分别比较；不能把联合训练看作通用最优求解证明。

### [A Unified Framework for Input Feature Attribution Analysis（按统一扰动条件比较 token 特征与 span 交互解释）](https://arxiv.org/html/2406.15085v1)

原榜 N251。§§2–4、Figs. 1–4。把单 token、token 交互和 span 交互映射到同一 sufficiency 和 comprehensiveness 测试，控制表示单位和保留比例。受扰输入的新分布与证据单位不等同因果归因，报告限原 BERT/BART 和语料。

### [HLQ: Fast and Efficient Backpropagation via Hadamard Low-rank Quantization（按输入梯度与权重梯度不同误差选择两条反传路径）](https://arxiv.org/html/2406.15102v1)

原榜 N259。§§4.1、5.1、6.1、7，Tables 1–5。dX 保完整收缩维后成对旋转、低位求积，dW 保样本或位置收缩维部分基底并做较高位宽计算。Table 1 的定点位宽敏感性和 Table 4 的 GPU layer shape 计时分开，保存输入驻留策略独立影响显存，§6.1 的计算与存储位宽字样不能互换。已整合唯一 owner；不授整个训练或 LLM 的统一加速。

### [Embracing Federated Learning: Enabling Weak Client Participation via Partial Model Training（让弱设备按可驻留子网加入异构训练并明确同步边界）](https://arxiv.org/html/2406.15125v1)

原榜 N275。Figs. 2–4/Tables 1–2。强节点训练完整网络，弱节点从声明的层边界开始只更新局部路径，按有效参与的权重分别聚合。需保上下游版本与异构预算，原 CIFAR/固定硬件只证特定分配，不推任意弱设备或非 IID 质量。

### [KalMamba: Towards Efficient Probabilistic State Space Models for RL under Uncertainty（把可并行的确定性状态预测与概率滤波后验分开）](https://arxiv.org/html/2406.15131v1)

原榜 N279。Figs. 1–5/Table 1。Mamba 产生动态条件，概率状态空间层用结构化滤波/平滑获得部署所需后验。图像与噪声状态的模拟回报、消费的历史工作量和单任务 wall-clock 分开，限声明线性层与后验条件，不等所有轨迹最优控制。 概率后验结构与确定性网络的分工限作者参数化，原模拟效率与下游控制质量各另看。

### [Younger: The First Dataset for Artificial Intelligence-Generated Neural Network Architecture（以统一算子图比较实际模型架构生成的结构约束）](https://arxiv.org/html/2406.15132v1)

原榜 N280。Tables 1–3/Figs. 1–3。对公开模型转成可统一处理的图并按图和算子维度评估生成，与单一 NAS 搜索空间分开。转换成功率、重名过滤和训练样本选择影响图人口，合法结构不证明稳定训练、运行和性能。

### [Hybrid Alignment Training for Large Language Models（交替执行指令与偏好监督并核目标冲突）](https://arxiv.org/html/2406.15178v1)

原榜 N291。Fig. 1/Tables 1–2。在相同模型分离 sequential 与交替的对照，用改写 EWC 约束某些已学参数以降低两类目标干扰。人工评价与训练奖励分开，需额外正则估计与训练回合；结果限作者普通摘要和对话测点。

### [UDA: A Benchmark Suite for Retrieval Augmented Generation in Real-world Document Analysis（把原始文档解析质量与已索引后的证据利用分开）](https://arxiv.org/html/2406.15187v1)

原榜 N294。Figs. 1–2/Tables 2–4。相同文本与表格问题配原 PDF/HTML，分别比较解析、检索和作答；文档版式与表格表示改变检索前可得信息。只取通用文档处理协议，不作财务或领域应用结论。

### [Reward Steering with Evolutionary Heuristics for Decoding-time Alignment（在生成阶段调度候选分支和奖励评估预算）](https://arxiv.org/html/2406.15193v1)

原榜 N297。Figs. 1–3/Tables 1–3。在分段候选生成中评估奖励，再有限替换较弱分支，比较同两种基座、奖励模型与替换周期。仅取普通答案偏好，候选、打分和回读耗时都需要算；无通用安全或偏好一致承诺。

### [Unsupervised Extraction of Dialogue Policies from Conversations（把口语对话抽取的意图和有向策略图分别验）](https://arxiv.org/html/2406.15214v1)

原榜 N305。Figs. 1–3/Tables 1–3。先用模型标注对话意图再以图提取通用路径，比较人工流程和模型标签。偏离主路径、表述和支持度不足时可能漏掉合理分支，仅保离线流程发现，不能授自动行动权限。

### [Large Batch Analysis for Adagrad Under Anisotropic Smoothness（在坐标尺度不一致条件下分析大批 Adagrad）](https://arxiv.org/html/2406.15244v1)

原榜 N314。§§3.2–5/相应理论结果和 logistic/Alpaca Tables 1–3。按各向异性平滑和坐标噪声分开控制梯度项，给出限定大批次的 Adagrad 与 SGD 收敛比较。样本效率、步数与实际吞吐不同，受理论假设、模型和监督数据约束，不作其他 optimizer 的普遍排序。 Ch28 优化器对照应保坐标条件，原定理与小规模有限实验留报告。

### [Unsupervised Morphological Tree Tokenizer（对词的字符层次编码后按词表自顶向下断词）](https://arxiv.org/html/2406.15245v1)

原榜 N315。原 MorphOverriding、Figs. 1–2 与 Tables 1–2。训练词内结构以较少割裂形态单元，再对照词法标注和固定词表的 WikiText103 语言建模。只保对具体形态和测量单位的收益，不从分词分数推任意语种或大模型兼容性。

### [MantisScore: Building Automatic Metrics to Simulate Fine-grained Human Feedback for Video Generation（以分项人评监督检验视频评价模型的相关性）](https://arxiv.org/html/2406.15252v1)

原榜 N318。Fig. 1/Tables 1–4。不同视频生成器的多维人工打分用于训练评价器，核评审者一致性与留出语料。个别审美和动作类的聚合相关性不能替代跨模型/分布人评；训练奖励若重用此评估器须独立守住评价。

### [Towards Fine-Grained Citation Evaluation in Generated Text: A Comparative Analysis of Faithfulness Metrics（把部分引文支持独立于全支持和不支持评估）](https://arxiv.org/html/2406.15264v1)

原榜 N321。Fig. 2/Tables 1–3。对原文—主张在相同样本上比较三种支持程度，分开相关性、分类和排序。不同指标未持续胜出，对应标注人口和主张粒度限定证据，支持引用不自动给回答真实保证。

### [Cognitive Map for Language Models: Optimal Planning via Verbally Representing the World Model（用可读环境图在受控任务区分到达率和最短路径）](https://arxiv.org/html/2406.15275v1)

原榜 N326。Figs. 1–3/Tables 1–2。对同一小网格分别提供显式地图、语言状态和不同回合提示，并检查目标可达与步数优。保环境规则和额外输入信息造成的变化，结果只支持原模拟规划协议，不能推出内部通用世界模型。

### [Learning Object Compliance via Young's Modulus from Single Grasps with Camera-Based Tactile Sensors（把示教台架中的触觉估计和材料参数真值误差分开）](https://arxiv.org/html/2406.15304v1)

原榜 N339。Figs. 1–6/原测试分组。并行夹取视觉触觉序列和已知加载条件，比较纯解析与混合模型对未见形状材料的数量级误差。以作者传感器和台架为限，变量形状、接触和材料非线性依然改变估计，不能由单次接触自动批准后续控制。

### [LongRAG: Enhancing Retrieval-Augmented Generation with Long-context LLMs（用粗粒度索引把更多证据筛选转给长上下文 reader）](https://arxiv.org/html/2406.15319v1)

原榜 N345。§§3.1–3.2、4.2–4.3，Figs. 1–2/Tables 1–3。把相关 Wikipedia 页面组成更大检索单元，区分检索向量的构造与传给 reader 的文本。报告同数据 NQ 和 HotpotQA 的不同 top-k、召回率与问答指标，较小索引换取每次更长 reader 输入；Ch76 的粒度与 reader 预算已经给出通用原则，本次仅报告具体工作点。

### [Bug In the Code Stack: Can LLMs Find Bugs in Large Python Code Stacks（用普通语法缺陷区分长代码中的定位与泛文本找针）](https://arxiv.org/html/2406.15325v1)

原榜 N347。Tables 1–3/Fig. 1。普通语法错误被放在不同长度、不同位置的 Python 读物中比较定位，实验没有把真实修复或通过项目测试当成同一任务。输入和样本构造不支持生产仓库风险结论。

### [Gradient-Mask Tuning Elevates the Upper Limits of LLM Performance（用当轮梯度选择更新支集并保留实际反传成本）](https://arxiv.org/html/2406.15330v1)

原榜 N350。Figs. 1–3/Tables 1–2。同一普通监督微调比较即时梯度大小筛选与一次性丢弃 delta，逐任务和保留比例复核。先形成梯度再筛权重更新仍需反传，稀疏更新比例不能直接换算为训练速度或推理资源。

### [GeoLRM: Geometry-Aware Large Reconstruction Model for High-Quality 3D Gaussian Generation（先提稀疏三维锚点再跨视角聚合局部纹理）](https://arxiv.org/html/2406.15333v1)

原榜 N352。Figs. 1–3/Tables 1–2。重建模块消费带位姿多视图，先定位稀疏候选，再用几何投影处的多视图特征细化高斯表征。完整单图路径可先用 SV3D 合成多视图，其图像来源与真实拍摄各自判断。输入实际视角数与作者显存设置、生成视角合成质量和既有几何准确性分开。

### [Multimodal Task Vectors Enable Many-Shot Multimodal In-Context Learning（用离线头激活摘要替代部分显式多模态示例）](https://arxiv.org/html/2406.15334v1)

原榜 N353。§§3.1–3.4、5.1–5.3，Fig. 1/Tables 1–4。用多个有示例的前向收集头激活均值，选作用位置并在新输入按所需任务介入；显式示例仍可共用。压缩上下文换取离线样本和头选择，所测视觉问答和分类的迁移不同，不能免对新任务重验。 Ch75 已区分条件表示身份和重新生成，保实验对头激活摘要、示例费与独立任务回归的量化测点。

### [Image Conductor: Precision Control for Interactive Video Synthesis（分别用相机和普通物体轨迹监督视频生成）](https://arxiv.org/html/2406.15339v1)

原榜 N355。Figs. 2–5/原运动比较。将相机与物体控制交独立低秩权重，训练数据选择与推理时去掉部分相机指导分开。限定普通影视资产制作，保轨迹缺乏可辨识时的冲突与输出不精确性，组合不等物理运动或轨迹安全认证。

### [Optimization Techniques for Unsupervised Complex Table Reasoning via Self-Training Framework v2（以未标注目标表上的自训练迭代修正合成样本偏差）](https://arxiv.org/html/2212.10097v2)

原榜 R418。v1 已有 SQL、算术和逻辑形式构造。v2 的自训练算法将预测后的伪标签数据重新进训练，并在 Fig. 6 对同一表任务比较多次迭代和不同初始训练数据。目标人口经过作者过滤，伪标签误差与覆盖成本须另测，不能当外域泛化。 仅报告当前实质差额与适用条件。

### [不确定性修订补跨分布判断与已知答题反退](https://arxiv.org/html/2305.13712v2)

[原榜 R426](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item426)。原 [v1](https://arxiv.org/html/2305.13712v1) 已含已知/未知与表达不确定的类别。v2 §§4.3、5.1/Figs.3–6/Tables 4–5 增同类监督与原 Llama 2 的 OOD SelfAware 对照，保 EER、F1 和已知问题答题退步。身份分布与阈值重要，限良性普通问答。 仅报告。

### [Directly Fine-Tuning Diffusion Models on Differentiable Rewards v2（补反传步数与裁剪预算的图像偏好优化对照）](https://arxiv.org/html/2309.17400v2)

原榜 R444。v1 已有 DRaFT 的可微奖励、截断和部分样本多样性退化。v2 附录 Figs. 28–29 新增固定图像偏好任务上的裁剪和步数交互，以及 HPSv2 对 PickScore 的跨指标正则比较。梯度优化适用条件只限普通图像偏好和样本设置，不扩展到风险目标。 仅报告当前实质差额与适用条件。

### [Jellyfish: A Large Language Model for Data Preprocessing v5（补同一数据准备任务的 8B 基座与监督解释分项）](https://arxiv.org/html/2312.01678v5)

原榜 R460。v4 已有 Mistral 7B 与 OpenOrca 13B、已见和未见数据任务。v5 §§3/6/Tables 4/6/11–12 把 Llama 3 8B 纳入，新增解释监督量、原基座一般任务与评审器分项。数据处理正确性与 GPT-4o 判断的理由质量是两条指标，不能用后者代替真实性。 仅报告当前实质差额与适用条件。

### [LLMs learn governing principles of dynamical systems, revealing an in-context neural scaling law v2（新增噪声动力学的 AR 与神经 AR 统计对照）](https://arxiv.org/html/2402.00795v2)

原榜 R471。v1 已有噪声 logistic map 学到的分布和 Fig.17/20 的比较。v2 Appendix A.6 增 AR1/NN-AR1 的匹配基线，只取基线已有的高斯条件结构与作者语言模型的拟合对照。拟合指数受尺度、温度与过程影响，只留受测分布范围。仅报告。

### [推理路径修订补两种基座和两项普通任务](https://arxiv.org/html/2402.03268v3)

[原榜 R472](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item472)。[v2](https://arxiv.org/html/2402.03268v2) 已有三个数学任务、LoRA、随机游走和长度对照。v3 §3.3 Table 1/Fig.6 加 Gemma 2B／Yi 6B 和 StrategyQA／LogicalDeduction。五任务平均与旧三任务非同任务组成，训练步数不代表相同 token 或净成本。图节点证所用分析代理，未证一般逻辑机制。 仅报告。

### [ApiQ: Finetuning of 2-Bit Quantized Large Language Model v3（从逐线性层初始化增加整 Transformer 块的激活重构）](https://arxiv.org/html/2402.05147v3)

原榜 R474。v2 已有激活误差和顺序传播的逐层 ApiQ、多组编码器评测。v3 §4.2/§5、Tables 2–3 增联合拟合一个 block 的量化参数及低秩支路，并给纯 PTQ 口径。依赖校准与同 precision/rank 的数据，对所试块形状有效，模型误差和可执行吞吐分开。 仅报告当前实质差额与适用条件。

### [Any-Precision LLM: Low-Cost Deployment of Multiple, Different-Sized LLMs v4（补渐增位宽的分项准备时间及 GEMM 形状对照）](https://arxiv.org/html/2402.10517v4)

原榜 R480。v3 已有 bitplane、增量 K-means 时间和端到端实验。v4 Table 4 改为五任务同位宽平均，Table 5 分单 seed 和增量准备，Fig.11 增 M=1–512 的 GEMM 形状对照。各实验限所测模型、GPU 和工作点。GEMM 变化与端到端费用需分开。仅报告。

### [Can LLMs Reason with Rules? Logic Scaffolding for Stress-Testing and Improving LLMs v3（增加规则过滤前后的人评留存与正确性检查）](https://arxiv.org/html/2402.11442v3)

原榜 R482。普通推理规则的制作、正负极性比较在 v2 已有。v3 附录 A.7 增逐过滤阶段的保留率和一组 100 条前后人验，A.6 给规则样本及人评接受率，区分更多通过与更强逻辑泛化。人群、英语句式和筛法限制所见。 仅报告当前实质差额与适用条件。

### [TEaR: Improving LLM-based Machine Translation with Systematic Self-Refinement v3（按少样本与迭代次数补同协议翻译对照）](https://arxiv.org/html/2402.16379v3)

原榜 R488。v2 已有框架、MQM、Table 2 的零样本和少样本同组人评，以及 Fig.7 的多轮敏感性。v3 Table 13 增 WMT23 中英 50 例跨模型逐轮结果，Tables 14–16 分别报告分数、改写次数和人评偏好。结果限原语言对、样例与判分器。按多次调用实际费用衡量。仅报告。

### [CORM: Cache Optimization with Recent Message for Large Language Model Inference v2（补 GQA 中共享 KV 的淘汰合并与分任务损失）](https://arxiv.org/html/2404.15949v2)

原榜 R518。v1 的最近查询评分与动态保留已在。v2 §§5.1–5.4/Tables 3–6 新增窗口与位置取法检查、GQA 时同组共享 KV 的保守判据和 Llama3-8B 分任务结果。规则和运行费用须随布局/窗口复核，极端高压缩率不作为普遍质量保证。 仅报告当前实质差额与适用条件。

### [Part-aware Shape Generation with Latent 3D Diffusion of Neural Voxel Fields v3（补文本条件三维形状与几何/局部纹理评价）](https://arxiv.org/html/2405.00998v3)

原榜 R522。原 v2 已有 shape latent、part decoder 与单图条件。v3 对非危险普通物体的文本条件在 Fig. 8 另给可视能力，Tables II–V 增明确分离的几何距离和部件/生成消融。保持原结构与重建质量区分，无跨域物理一致性。 仅报告当前实质差额与适用条件。

### [Efficient Data Generation for Source-grounded Information-seeking Dialogs: A Use Case for Meeting Transcripts v2（补同骨干在不同数据构建下的会议证据对照）](https://arxiv.org/html/2405.01121v2)

原榜 R523。v1 已有源文档归因训练、MISeD/WOZ 及 QMSum 应答。v2 Table 4/§7.4 新增同 Gemini Pro 经不同训练数据在 200 条 WOZ 的比较，分开引用支持与应答完整性。人评和自动评分协议限定结论，不能把引用自动授事实。 仅报告当前实质差额与适用条件。

### [硬件代理修订补固定设备对照与不确定性校准](https://arxiv.org/html/2405.10299v2)

[原榜 R524](https://web.archive.org/web/20240624013200id_/https://arxiv.org/list/cs/new#item524)。[v1](https://arxiv.org/html/2405.10299v1) 已使用 Q-Q 图、分位数回归代理和搜索。v2 §3.3 Fig.4/Table 2 与 Appendix D 新增三类分布代理及预测区间。分别限定 Xeon 延迟与 V100 能耗的图，和 H100 延迟与 RTX2080 能耗的表。架构留出、硬件测量噪声、模拟 Pareto 与实测各按原站位，平均排序不能替代校准。 仅报告。

### [GLM-4 公开模型仓加入 FlashAttention 2 路径](https://huggingface.co/zai-org/glm-4-9b-chat/discussions/51)

[HF #51](https://huggingface.co/zai-org/glm-4-9b-chat/discussions/51) 06-24T06:24:49Z 公开、06:38:15Z 合入文本模型 `10b3f35a…`。[原 GH public Push](https://data.gharchive.org/2024-06-24-15.json.gz) `39568094811` `15:45:09Z` 从 `5722878…` 到 `e5b56304…`，定位 CLI 同日公告与注释；又实取 [GLM-4V `fe11ac1a…`](https://huggingface.co/zai-org/glm-4v-9b/tree/fe11ac1a133a59a1db8d630789fd157c0ccf55c3) 15:47:00Z 版本对象作同族实现证据。对读前后 `modeling_chatglm.py`/`config.json`，实际增加独立的 eager/SDPA/FlashAttention 2 分派，两个默认配置仍是 `sdpa`。Flash 路径处理 padding 的变长输入和版本相关 mask，一些形状需另验，示例写支持不等默认生效或已跑 GPU。文本模板 27f80674… 的主体名称字符串更换不算工具新协议。核原实现与部署兼容角色，仅报告。

### [Llama Cookbook #570：RAG 示范统一文档状态与输入上下文](https://github.com/meta-llama/llama-cookbook/pull/570)

[当日公开原档](https://data.gharchive.org/2024-06-24-5.json.gz) `39548156106` 05:07:24Z 推到作者 fork 的 `a4b07c08…`，`39548198866` 05:09:45Z 开始父仓 PR，头同 SHA。补丁只改变示例 notebook：显式使用 `format_docs` 供生成上下文，状态由字符串列表说明改为 `Document` 列表并搬动 import。仅证静态类型与示例序列化边界，未跑 LangGraph 或真实请求；后窗 main 合并不重计同一差分。因实际更正消费类型定点深入，Books 无需随示例改写。

## 5. 缺口与下一步

- 本窗终态保留项。§2 所列旧研究目录、Seed 的 5 个论文和 29 个博客差额、百度移除的 `baseModel` 列表和详情契约以及 MiniMax 旧入口未恢复。取得目标日原目录、固定接口/工件或同身份的公开正文后，仅复核相关来源。未取得内容不用于正面证据、Books 或无遗漏断言。
- GLM 的可选后端由当日工件支持。不同版本、混合 padding 和模型设备矩阵的兼容性需要运行证据。可复查的历史安装测试或匹配运行记录到达后，只重开相应版本的部署结论。工程示例本身没有运行；报告收的是真实差分。
- 腾讯混元整源及已识别同身份、已停的具名 Google OpenReview 保持停止，按明确授权或获准直接材料定点重开。
- 窗外手交。Meta 研究工具的 RCA 正文为 UTC 06-24T16:00:57，属 06-25 北京日；Cookbook #573 的当窗后 main 时间另核。仅交各自真实归档日，不改本日候选。

## 6. 复核

复核者：/root/week_acceptance（非本日作者）
结论：通过

- 重新解析两份 Monday 原件和四份旧榜边界。Monday 三栏 359/52/238，共 649 唯一身份。核原榜角色、DataCite 与 OAI、14 项固定来源和两项具名补检的日界及实际停止位置。两份原小时 GHArchive 复算 176,014 与 255,724 条，识别与所列 SHA 相符的三条 public 事件。
- 复核 87 个候选的原件身份、精确版本、准入、证据段和 Books 决定。14 条重要修订按前后稿限定采用范围。特别对读 v3/v4 多轮 Agent 失效例，确认同图、同局限、同统计，予以关闭。翻译的人评与多轮指标、Any-Precision 的准备时间与 GEMM、时序基线和新增原论文分别纠正。抽检准入外材料按来源和理由分层，覆盖早同核 NAVSIM/ICLR、普通任务弱证据、旧版本表迁移、拒用高风险身份和工程重复角色。原始宽榜非主题材料未逐篇全文。
- 核两处独立写后回执与当前书稿段落仍完整，沿各自实际变更时的文件版本验证。保留 §5 可定点恢复的来源边界和用户停止。V3、相对链接、实际配对、两侧 Git 空白检查及报告自身 Markdown 尾空格通过。本窗无剩余可执行工作。
- `/root` 独立实读 Ch45 MoA 写前与写后，实际新增一段，写前 `d4eab3da8ac0…`，写后 `ee1390d049a9…`，索引 `bc8b61d6cc2a…` 保留，原 Duo 与多模态段落相接。保固定前缀、逐头长度规则、密度及实际执行限制。
- `/root` 独立核 Ch28 HLQ 写前与写后，实际新增一段，写前 `e41945438615…`，写后 `dd47fc348869…`，索引 `14e46c374ca4…` 保留，原 DropBP、MSQ 与相邻论证连续。保完整收缩与投影误差、驻留和计算时延分开。
