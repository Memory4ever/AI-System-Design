# Daily Research — 2024-06-12

**规范：** V3
**窗口：** 2024-06-11 ～ 2024-06-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:58:45+08:00

## 1. 结论

- LoRA 初始谱选择要先定位保护旧能力还是预览新指令。CorDA 对两个校准人口取的谱端不同，Ch30 已加入适配分工及初始等价的边界。PowerInfer-2 的受测手机 4-bit 布局允许按真实 Gate 结果决定是否读第二段，Ch54 收录条件、缓存、误判与后备路径。
- Apple 的端侧模型和服务模型共用 GQA 与输入/输出 embedding 思路，端侧低位权重和功能 adapter 各有内存预算。PCC 承诺让设备只交付请求给具备可验软件身份的节点，需区分初始架构与后来镜像发布。
- Qwen2 的新增 vLLM 表在所测两种请求总量下没有支持 MoE 比 dense 更快的文字概括。Core ML Tools 8.0b1 以明确的规格和函数入口封装共享常量，加载状态与实际端侧资源要分别验证。
- 原榜 1,333 个唯一身份。证据表 71 家族，其中原榜 53 New、3 Cross、11 Replacement，另有 4 具名工程事件。37 深入、34 标准，2 项整合、69 项仅报告；14 个重要同族增量分开登记。整日报通过独立复核，具名保留见第 5 节。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[News RSS](https://openai.com/news/rss.xml)、[API 历史](https://developers.openai.com/api/docs/changelog)、[Python 工件](https://pypi.org/pypi/openai/json)，校对 WWDC 合作原回放。 | 已检查 | Apple 合作原回放在目标北京日可读，RSS 日字段较早，首公开时刻未强推；本窗无 Python SDK 首文件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API 历史](https://platform.claude.com/docs/en/release-notes/overview)、[Python 工件](https://pypi.org/pypi/anthropic/json)与 06-10 至 06-12 原入口 CDX。 | 受阻 | 当窗无 SDK 首文件；可见主要邻近版本为 05-30 Tools GA 和 06-20 Sonnet，同期完整 Research 目录未恢复。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)及[博客 p9](https://deepmind.google/blog/page/9/)、[Google Research 06 月](https://research.google/blog/2024/06/)及[论文 年筛](https://research.google/pubs/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 所见目录不能完整复原单日；可识别的 Google OpenReview 同身份保持停止。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[Engineering 06 月](https://engineering.fb.com/2024/06/)、Llama 3 与 Cookbook 的日期边界及 [#558](https://github.com/meta-llama/llama-cookbook/pull/558)。 | 受阻 | 具名新训练入口及边界查清。FAIR 原目录捕获落在前、后窗；H2O needle 在 [#411](https://github.com/meta-llama/llama-cookbook/pull/411)合入前移出，主线实际合入在 06-18，原分支公开时钟缺口见 §5。 |
| SRC-QWEN | [官方博客 p7](https://qwenlm.github.io/page/7/)、Qwen 与 Qwen-VL 主仓和 [#527](https://github.com/QwenLM/Qwen3/pull/527) 原 PR 与原差分。 | 已检查 | Qwen2 启动已处理。#527 的 vLLM 实测表为新增证据；更名和后续同值文字不增评分。 |
| SRC-DEEPSEEK | [官方入口](https://www.deepseek.com/)、[API](https://api-docs.deepseek.com/updates/)、[V2](https://github.com/deepseek-ai/DeepSeek-V2)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder)主线及 [V2 工件](https://huggingface.co/deepseek-ai/DeepSeek-V2/commits/main)。 | 已检查 | 未见这些范围内的当窗独立研究或版本；不从当前目录推历史全量。 |
| SRC-MOONSHOT | [技术博客](https://platform.kimi.com/blog)、[变更日志](https://platform.kimi.com/blog/posts/changelog)、[Cookbook](https://github.com/MoonshotAI/MoonshotAI-Cookbook)目标主线与同期 CDX。 | 受阻 | 历史研究完整日目录未恢复；可见仓与变更入口没有当窗具日的新候选。 |
| SRC-TENCENT-HUNYUAN | 腾讯混元全源及可识别同身份按用户决定停止。 | 受阻 | 未访问，恢复须明确解除。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[发布日志](https://docs.z.ai/release-notes/new-released)、GLM-4、ChatGLM3、CogVLM 及 [CogVLM2 #89](https://github.com/zai-org/CogVLM2/pull/89)。 | 受阻 | #89 当窗合入，和前日报已证公开 PR 同差分；未发现本事件自身的新证据。同期 Research 全目录未恢复。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)、[2024 论文分组](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true)、[组织仓](https://github.com/ByteDance-Seed)、[火山 2024](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 实收论文 47/52、技术页 2/31。ARM 与 TiTok 两条本窗显示字段，确切原稿提交另属后窗，目录字段未证明首次可读。 |
| SRC-BAIDU-ERNIE | [ERNIE 博客](https://ernie.baidu.com/blog/zh/)、[千帆官方同年更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、Paddle ERNIE 主线及 erniebot、qianfan 首文件。 | 受阻 | 2024 正文有 06-09 与 06-13 条目，未见 06-11，两个 SDK 无当窗首文件；完整历史博客未恢复。 |
| SRC-XIAOMI-MIMO | [MiMo 项目入口](https://mimo.xiaomi.com/)、[可定日精确报告](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 对应 MiMo 研究项目晚于 2024-06-11。 |
| SRC-MINIMAX | [英文末页](https://www.minimax.io/api/news?page=9&locale=en)、[中文末页](https://www.minimaxi.com/api/news?page=9&locale=zh)，检查 p8–10、[官方 GitHub](https://github.com/MiniMax-AI) 与 [Agent 技术博客](https://agent.minimax.io/docs/techblog)。 | 受阻 | 语言分页 p10 均空；p9 现行最早分别 2025-02 与 2024-10，未覆盖目标日。 |
| SRC-ARXIV | [原榜首份](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new)、[第二份](https://web.archive.org/web/20240611153529id_/https://arxiv.org/list/cs/new)，按原分类和题摘；[DataCite](https://api.datacite.org/dois?client-id=arxiv.content)注册日期及 [OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-06-11&until=2024-06-11&set=cs)作交叉。 | 已检查 | 原榜 666 New、99 Cross、568 Replacement。两份内标 Tuesday 11 June 且字节相同。DataCite 本窗 1,395 个注册身份，含原榜全体 765 New/Cross；注册与发布日期分开。 |
| 表外：[Apple](https://github.com/apple/coremltools/releases/tag/8.0b1) | 定点 WWDC 原 Apple Developer 可读页面、[Core ML Tools 8.0b1](https://api.github.com/repos/apple/coremltools/releases/tags/8.0b1)、固定 tag 源码与 [首 wheel](https://pypi.org/project/coremltools/8.0b1/)。 | 已检查 | 本窗各自确认端与云模型技术原文、PCC 防御原文和 Core ML beta；开幕新闻与 API 合作承担日期和可用范围旁证。 |
| 表外：[PyPI](https://pypi.org/) | 检查 OpenAI、Anthropic、erniebot、qianfan 及具名 Core ML Tools 的首文件上传时刻。 | 已检查 | 仅定点 Apple beta 提供本日报新工件，工件元数据不能证明线上模型端行为。 |

[实际来源和日期回执](../_sources/daily-20240612/SOURCE_EVIDENCE.md) · [原榜、精确版本和代表排除](../_sources/daily-20240612/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [The Factorization Curse: Which Tokens You Predict Underlie the Reversal Curse and More](https://arxiv.org/html/2406.05183v1) | 2024-06-11 | 训练目标的条件分解影响同一事实从何方向可读。随机掩码人口与显式逆序数据是可区分的设计选择。 3+2+2=7 | 深入完成 | 仅报告 |
| [The Unmet Promise of Synthetic Training Images: Using Retrieved Real Images Performs Better](https://arxiv.org/html/2406.05184v1) | 2024-06-11 | 生成数据应与其训练来源中直接检索的真实图像对照。适配样本预算、词标签与同源真实数据保持对应。 2+2+3=7 | 深入完成 | 仅报告 |
| [DiffusionPID: Interpreting Diffusion via Partial Information Decomposition](https://arxiv.org/html/2406.05191v1) | 2024-06-11 | 扩散提示语的作用可拆单独与联合作用。用信息分解给像素级代理，保干预与因果解释边界。 2+2+2=6 | 深入完成 | 仅报告 |
| [Retrieval & Fine-Tuning for In-Context Tabular Models](https://arxiv.org/html/2406.05207v1) | 2024-06-11 | 表格 ICL 的条件人口和适配可以共同优化。检索只取邻近样本，并单验近似邻居下的端到端微调。 2+2+2=6 | 标准完成 | 仅报告 |
| [On Subjective Uncertainty Quantification and Calibration in Natural Language Generation](https://arxiv.org/html/2406.05213v1) | 2024-06-11 | 开放生成的校准要先声明输出效用与可用动作。把主观效用、实际效用和知识不确定性分别检验。 3+2+2=7 | 深入完成 | 仅报告 |
| [GCAPS: GPU Context-Aware Preemptive Priority-based Scheduling for Real-Time Tasks](https://arxiv.org/html/2406.05221v1) | 2024-06-11 | GCAPS 新技术稿增加默认 Tegra RR 下的响应时间参照。重审默认调度的忙等和自挂起路径与同类受限台架。 同族新增技术证据，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [CorDA: Context-Oriented Decomposition Adaptation of Large Language Models](https://arxiv.org/html/2406.05223v1) | 2024-06-11 | 适配低秩方向的选择要绑定保护人口还是目标任务人口。两类激活统计决定不同分解和可训练谱端。 3+2+2=7 | 深入完成 | 整合 `TRAIN-LORA` [Ch30 初始化、缩放与因子优化的几何](../../../../books/part-04-training-system/30-lora.md#初始化缩放与因子优化的几何) |
| [Federated LoRA with Sparse Communication](https://arxiv.org/html/2406.05233v1) | 2024-06-11 | 通信稀疏不必冻结本地 adapter。上/下行的稀疏对象与客户端的稠密梯度状态分开。 2+2+2=6 | 标准完成 | 仅报告 |
| [VTrans: Accelerating Transformer Compression with Variational Information Bottleneck based Pruning](https://arxiv.org/html/2406.05276v1) | 2024-06-11 | 结构裁剪须同时决定词向量、头与层的实际可执行尺寸。VIB 在训练形成掩码之后另验真实运行路径。 2+2+2=6 | 标准完成 | 仅报告 |
| [SuperPos-Prompt: Enhancing Soft Prompt Tuning of Language Models with Superposition of Multi Token Embeddings](https://arxiv.org/html/2406.05279v1) | 2024-06-11 | 软提示可在冻结的词向量上学混合而非调全部嵌入。权重学习、候选选择与低数据任务须同时对照。 2+2+2=6 | 标准完成 | 仅报告 |
| [Scalable and Programmable Look-Up Table based Neural Acceleration (LUT-NA) for Extreme Energy Efficiency](https://arxiv.org/html/2406.05282v1) | 2024-06-11 | 查表替乘法必须把表容量与数值位宽连同精度一起计。高位拆分、低位并行和替代乘法阵列各有代价。 2+2+2=6 | 标准完成 | 仅报告 |
| [LoCoCo: Dropping In Convolutions for Long Context Compression](https://arxiv.org/html/2406.05317v1) | 2024-06-11 | 压缩缓存可以在块间用学习到的局部合并。原层缓存的 K/V 表示在压缩之后变成有条件的近似状态。 3+3+2=8 | 深入完成 | 仅报告 |
| [Teaching-Assistant-in-the-Loop: Improving Knowledge Distillation from Imperfect Teacher Models in Low-Budget Scenarios](https://arxiv.org/html/2406.05322v1) | 2024-06-11 | 教师不完美时分开监督、示例和反馈。把助教收入的具体监督角色和多阶段成本列开。 2+2+2=6 | 标准完成 | 仅报告 |
| [Investigating and Addressing Hallucinations of LLMs in Tasks Involving Negation](https://arxiv.org/html/2406.05494v1) | 2024-06-11 | 否定句的事实证据应区别情境生成与封闭问答。固定实体和语义条件看片段出错与计分分母。 2+2+2=6 | 标准完成 | 仅报告 |
| [GrowOVER: How Can LLMs Adapt to Growing Real-World Knowledge?](https://arxiv.org/html/2406.05606v1) | 2024-06-11 | 变化事实的评测应按快照序列比较。区分现有知识、快照新增证据与生成覆盖。 2+2+2=6 | 标准完成 | 仅报告 |
| [PaRa: Personalizing Text-to-Image Diffusion via Parameter Rank Reduction](https://arxiv.org/html/2406.05641v1) | 2024-06-11 | 相近秩减法仍须控制权重模块与概念保留。个性化的主体一致性和新提示组合分开验。 2+2+2=6 | 标准完成 | 仅报告 |
| [Visual Prompt Tuning in Null Space for Continual Learning](https://arxiv.org/html/2406.05658v1) | 2024-06-11 | 持续视觉提示的可训练方向可由旧特征约束。零空间依赖当前线性条件及旧数据统计。 2+2+2=6 | 标准完成 | 仅报告 |
| [MS-HuBERT: Mitigating Pre-training and Inference Mismatch in Masked Language Modelling methods for learning Speech Representations](https://arxiv.org/html/2406.05661v1) | 2024-06-11 | 语音掩码预训练要检查真实读者是否见到同类状态。比较掩码目标与未掩码推理的条件差。 2+2+2=6 | 标准完成 | 仅报告 |
| [Flow of Reasoning: Efficient Training of LLM Policy with Divergent Thinking](https://arxiv.org/html/2406.05673v1) | 2024-06-11 | 多分枝策略训练应分别计探索与筛选所选样本。分枝复用要同良性任务的全预算对照。 2+2+2=6 | 标准完成 | 仅报告 |
| [SinkLoRA: Enhanced Efficiency and Chat Capabilities for Long-Context Large Language Models](https://arxiv.org/html/2406.05678v1) | 2024-06-11 | 局部窗口和 attention sink 需要明确覆盖关系。长上下文训练图与推理读出不能靠窗口名义对齐。 2+2+2=6 | 标准完成 | 仅报告 |
| [VillagerAgent: A Graph-Based Multi-Agent Framework for Coordinating Complex Task Dependencies in Minecraft](https://arxiv.org/html/2406.05720v1) | 2024-06-11 | 任务图应明示哪些节点仍依赖已有结果。仅在指定游戏任务比较图式与原有 Agent 控制。 2+2+2=6 | 标准完成 | 仅报告 |
| [Gentle-CLIP: Exploring Aligned Semantic In Low-Quality Multimodal Data With Soft Alignment](https://arxiv.org/html/2406.05766v1) | 2024-06-11 | 低质量图文的对齐不必全用硬配对标签。把弱配对的训练目标和额外训练数据分开比较。 2+2+2=6 | 标准完成 | 仅报告 |
| [MLCM: Multistep Consistency Distillation of Latent Diffusion Model](https://arxiv.org/html/2406.05768v1) | 2024-06-11 | 扩散学生的多步一致性要绑定蒸馏的步网格。用同底座证据分别验速度、质量及 LoRA 开销。 3+2+2=7 | 深入完成 | 仅报告 |
| [OD-DETR: Online Distillation for Stabilizing Training of Detection Transformer](https://arxiv.org/html/2406.05791v1) | 2024-06-11 | 在线教师可同时影响匹配信号和预测目标。用独立消融证明稳定性不只来自加训练。 2+2+2=6 | 标准完成 | 仅报告 |
| [RE-RAG: Improving Open-Domain QA Performance and Interpretability with Relevance Estimator in Retrieval-Augmented Generation](https://arxiv.org/html/2406.05794v1) | 2024-06-11 | 检索相关和答案正确须用两种监督读法。将相关估计器与生成器协同训练，保共享误差。 2+2+2=6 | 标准完成 | 仅报告 |
| [Do Prompts Really Prompt? Exploring the Prompt Understanding Capability of Whisper](https://arxiv.org/html/2406.05806v1) | 2024-06-11 | ASR 中的提示可能只影响词面而未遵循意图。用改变任务指令与目标词的配对条件区分。 2+2+2=6 | 标准完成 | 仅报告 |
| [Unified Text-to-Image Generation and Retrieval](https://arxiv.org/html/2406.05814v1) | 2024-06-11 | 同一文本意图的图像应区分生成与检索的供给。用同一评分人群核实际合并任务，不把候选覆盖合并成总分。 2+2+2=6 | 标准完成 | 仅报告 |
| [Attention as a Hypernetwork](https://arxiv.org/html/2406.05816v1) | 2024-06-11 | 数据依赖读出可用条件权重分解解释。超网络等价只对原方程与特定任务设置成立。 3+2+2=7 | 深入完成 | 仅报告 |
| [Distributional Preference Alignment of LLMs via Optimal Transport](https://arxiv.org/html/2406.05882v1) | 2024-06-11 | 偏好可在分位数层约束整体分布。分清独立配对与同批分布排序、以及有限样本误差。 3+2+2=7 | 深入完成 | 仅报告 |
| [Information Theoretic Guarantees For Policy Alignment In Large Language Models](https://arxiv.org/html/2406.05883v1) | 2024-06-11 | 对齐后的策略若换相似性标尺须重新说明数学保证。明确受控的参考分布与优化目标。 2+2+3=7 | 深入完成 | 仅报告 |
| [Why Don't Prompt-Based Fairness Metrics Correlate?](https://arxiv.org/html/2406.05918v1) | 2024-06-11 | 公平评估指标纠缠提示语与聚合方式。评估变体的一致性应单测。 2+2+2=6 | 标准完成 | 仅报告 |
| [Hello Again! LLM-powered Personalized Agent for Long-term Dialogue](https://arxiv.org/html/2406.05925v1) | 2024-06-11 | 长对话的短期会话和跨会话画像供给分开。跨人群效用不能由自动评价读出。 2+2+2=6 | 标准完成 | 仅报告 |
| [Safety Alignment Should Be Made More Than Just a Few Tokens Deep](https://arxiv.org/html/2406.05946v1) | 2024-06-11 | 拒答评估需要区分开头的行为与持续输出。只取原论文防护检查和一般能力的并行读数。 3+2+2=7 | 深入完成 | 仅报告 |
| [Turbo Sparse: Achieving LLM SOTA Performance with Minimal Activated Parameters](https://arxiv.org/html/2406.05955v1) | 2024-06-11 | 稀疏神经元与 MoE 激活参数不能混成同一节省。分开模型训练、激活稀疏与端到端吞吐。 3+3+2=8 | 深入完成 | 仅报告 |
| [ShiftAddLLM: Accelerating Pretrained LLMs via Post-Training Multiplication-Less Reparameterization](https://arxiv.org/html/2406.05981v1) | 2024-06-11 | 后训练乘法替换同时约束输出误差和表表示。判断低位码的运算分解是否真的更快。 3+3+2=8 | 深入完成 | 仅报告 |
| [RepoQA: Evaluating Long Context Code Understanding](https://arxiv.org/html/2406.06025v1) | 2024-06-11 | 代码长上下文要用定位问题区分长度与理解。多语言函数检索需要标出候选和位置。 2+2+2=6 | 标准完成 | 仅报告 |
| [Efficient k-Nearest-Neighbor Machine Translation with Dynamic Retrieval](https://arxiv.org/html/2406.06073v1) | 2024-06-11 | 翻译检索的近邻预算可由查询条件改变。将检索门控与 datastore 压缩分别对照。 2+2+2=6 | 标准完成 | 仅报告 |
| [StreamAtt: Direct Streaming Speech-to-Text Translation with Attention-based Audio History Selection](https://arxiv.org/html/2406.06097v1) | 2024-06-11 | 实时语音翻译的历史选择需要与字面输出时序分开。利用注意力选择过去音频条件，比较其停留成本。 2+2+2=6 | 标准完成 | 仅报告 |
| [Recurrent Context Compression: Efficiently Expanding the Context Window of LLM](https://arxiv.org/html/2406.06110v1) | 2024-06-11 | 循环上下文的重建训练与最终问答不是同目标。分开下一轮压缩状态、重建准确率和下游消费。 3+2+2=7 | 深入完成 | 仅报告 |
| [Enhancing Long-Term Memory using Hierarchical Aggregate Tree for Retrieval Augmented Generation](https://arxiv.org/html/2406.06124v1) | 2024-06-11 | 分层聚合检索由状态构造和遍历共同决定。记忆的抽取、摘要损失和检索成本要各有预算。 2+2+2=6 | 标准完成 | 仅报告 |
| [Stronger, Faster, and Cheaper Log Parsing with LLMs](https://arxiv.org/html/2406.06156v1) | 2024-06-11 | 日志模板生成的样本选择可以独立校准。分开样本成本、归并精度与在线解析工作。 2+2+2=6 | 标准完成 | 仅报告 |
| [PAC-Bayes Analysis for Recalibration in Classification](https://arxiv.org/html/2406.06227v1) | 2024-06-11 | ECE 的分桶偏差、样本泛化差和模型拟合要分开。再校准时把后验与先验的偏移和独立评估计入。 3+2+2=7 | 深入完成 | 仅报告 |
| [PowerInfer-2: Fast Large Language Model Inference on a Smartphone](https://arxiv.org/html/2406.06282v1) | 2024-06-11 | PowerInfer-2 技术稿分开首段神经元权重读与条件第二读。手机 prefill 和解码各有放置，本日只计精确文章新增的判定与读入条件。 同族新增技术证据，重要修订，不重复评分 | 深入完成 | 整合 `INFER-GPU-MEMORY` [Ch54 移动权重与外存读策略](../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位) |
| [Symmetric Dot-Product Attention for Efficient Training of BERT Language Models](https://arxiv.org/html/2406.06366v1) | 2024-06-11 | 注意力评分的对称约束必须与服务用法分别评估。较少投影参数或更快预训练来自具体 Encoder 对照。 2+2+2=6 | 标准完成 | 仅报告 |
| [Low-Rank Quantization-Aware Training for LLMs](https://arxiv.org/html/2406.06385v1) | 2024-06-11 | 低秩更新可进入目标量化支路而不保存整份可训练基座。训练低秩和最终折叠成合法低位制品分别验。 3+3+2=8 | 深入完成 | 仅报告 |
| [Should We Fine-Tune or RAG? Evaluating Different Techniques to Adapt LLMs for Dialogue](https://arxiv.org/html/2406.06399v1) | 2024-06-11 | 知识注入的适配结果应区分信息供给与对话自然度。比较检索、多轮技巧和固定微调预算，不用一个得分替代阅读。 2+2+2=6 | 标准完成 | 仅报告 |
| [An Improved Empirical Fisher Approximation for Natural Gradient Descent](https://arxiv.org/html/2406.06420v1) | 2024-06-11 | 经验 Fisher 的近似不能当成真实自然梯度。将统计近似、逆矩阵步长与实际训练实证分开。 3+2+2=7 | 深入完成 | 仅报告 |
| [Margin-aware Preference Optimization for Aligning Diffusion Models without Reference](https://arxiv.org/html/2406.06424v1) | 2024-06-11 | 扩散偏好需要把参考错配与 margin 效果分开。固定生成设置对偏好训练和纯质量单独评价。 2+2+2=6 | 标准完成 | 仅报告 |
| [LLM Dataset Inference: Did you train on my dataset?](https://arxiv.org/html/2406.06443v1) | 2024-06-11 | 训练数据归属的统计证据需要独立参考分布。比较跨数据集差异与单例隶属的可判定性。 2+2+2=6 | 深入完成 | 仅报告 |
| [Evaluating the Retrieval Component in LLM-Based Question Answering Systems](https://arxiv.org/html/2406.06458v1) | 2024-06-11 | 检索模块和生成模块的错误应有分离评估。追踪候选支持信息与实际最终回答的关系。 2+2+2=6 | 标准完成 | 仅报告 |
| [Reasoning in Token Economies: Budget-Aware Evaluation of LLM Reasoning Strategies](https://arxiv.org/html/2406.06461v1) | 2024-06-11 | 推理报告要有预算的比较坐标。对应推理策略更换时保实际输出 token 与认知校准读数。 2+2+2=6 | 标准完成 | 仅报告 |
| [When is Multicalibration Post-Processing Necessary?](https://arxiv.org/html/2406.06487v1) | 2024-06-11 | 多组后处理的最差校准误差可与总体准确率目标冲突。应在相同留出预算同时看 ERM、普通校准与组校准。 3+2+2=7 | 深入完成 | 仅报告 |
| [Autoregressive Model Beats Diffusion: Llama for Scalable Image Generation](https://arxiv.org/html/2406.06525v1) | 2024-06-11 | 图像自回归路线的比较须分 tokenizer、序列长度和生成主体。把 Llama 结构复用与用量约束下的扩散比较分层。 3+2+3=8 | 深入完成 | 仅报告 |
| [Autoregressive Diffusion Transformer for Text-to-Speech Synthesis](https://arxiv.org/html/2406.05551v1) | 2024-06-11 | 自回归发声可把段间时序和段内扩散去噪分开。生成时钟、音频质量和缓存成本需要相同台架。 2+2+2=6 | 标准完成 | 仅报告 |
| [MHS-VM: Multi-Head Scanning in Parallel Subspaces for Vision Mamba](https://arxiv.org/html/2406.05992v1) | 2024-06-11 | 视觉状态扫描可将不同顺序的信号放进并行子空间。模型质量和多个扫描头的额外状态不能混算。 2+2+2=6 | 标准完成 | 仅报告 |
| [Distribution-Free Predictive Inference under Unknown Temporal Drift](https://arxiv.org/html/2406.06516v1) | 2024-06-11 | 未知时间漂移下的预测覆盖要声明允许的序列条件。对模型预测值的区间校准与统计样本依赖分别读。 2+2+2=6 | 标准完成 | 仅报告 |
| [DAPR: A Benchmark on Document-Aware Passage Retrieval](https://arxiv.org/html/2305.13915v4) | 2024-06-11 | DAPR v4 补长上下文编码器和更深候选证据。同一家族的召回与文档上下文可见条件分别过验。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ZSC-Eval: An Evaluation Toolkit and Benchmark for Multi-agent Zero-shot Coordination](https://arxiv.org/html/2310.05208v2) | 2024-06-11 | ZSC-Eval v2 增游戏间迁移与伙伴配置边界。对抗合作任务的排序不能用单一伙伴人口签收。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Extreme Compression of Large Language Models via Additive Quantization](https://arxiv.org/html/2401.06118v3) | 2024-06-11 | AQLM v3 增 end-to-end 校准与 MoE 位宽工作点。同一加法量化需要把优化范围和推理比较付费分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MAGDi: Structured Distillation of Multi-Agent Interaction Graphs Improves Reasoning in Smaller Language Models](https://arxiv.org/html/2402.01620v2) | 2024-06-11 | MAGDi v2 补结构边和教师—学生对照。区分图结构选边与聚合时模型规模的收益。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [BRAIn: Bayesian Reward-conditioned Amortized Inference for natural language generation from feedback](https://arxiv.org/html/2402.02479v2) | 2024-06-11 | BRAIn v2 明列梯度方差与归一基线对照。把 reward 分布匹配与实际降方差切片分开评估。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [AttnLRP: Attention-Aware Layer-Wise Relevance Propagation for Transformers](https://arxiv.org/html/2402.05602v2) | 2024-06-11 | AttnLRP v2 增归一层守恒的解释边界与视觉尺度反侧。扰动曲线与解释值守恒不可替代。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ClashEval: Quantifying the tug-of-war between an LLM's internal prior and external evidence](https://arxiv.org/html/2404.10198v2) | 2024-06-11 | ClashEval v2 单列先验正确和外部证据正确的两类误判。准确率与偏向哪个答案应以同题条件分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [When to Trust LLMs: Aligning Confidence with Response Quality](https://arxiv.org/html/2404.17287v2) | 2024-06-11 | CONQORD v2 扩评到底座不同的置信与答案对照。固定模型和任务人口再看口述置信的可校准性。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Efficient LLM Comparative Assessment: a Product of Experts Framework for Pairwise Comparisons](https://arxiv.org/html/2405.05894v2) | 2024-06-11 | PoE 比较评估 v2 补非对称比较与更多任务工作点。比较开销约束与全局综合排序要一同说明。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Enhancing Visual-Language Modality Alignment in Large Vision Language Models via Self-Improvement](https://arxiv.org/html/2405.15973v3) | 2024-06-11 | SIMA v3 增模型大小与重复自改的受限对照。应分开同一数据的训练轮数与重新生成的迭代次数。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [One Token Can Help! Learning Scalable and Pluggable Virtual Tokens for Retrieval-Augmented Large Language Models](https://arxiv.org/html/2405.19670v3) | 2024-06-11 | 虚拟检索 token v3 补非 QA 与实现/激活的接口界限。对既有压缩机制须分开新增任务人口和码长。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Qwen2 #527](https://github.com/QwenLM/Qwen3/pull/527) | 2024-06-11 | Qwen2-MoE 增 vLLM 实测的输入长度与吞吐两个工作点。重标旧 Transformers 表不作新实验，同族重要修订，不重复评分。 | 深入完成 | 仅报告 |
| [Core ML Tools 8.0b1](https://github.com/apple/coremltools/releases/tag/8.0b1) | 2024-06-11 | 新打包 API 在一个 ML Program 包中登记并选择多个函数，打包时复用相同常量。预览版本的格式和状态兼容需单验。2+2+2=6。 | 深入完成 | 仅报告 |
| [Apple Foundation Models 端侧与服务模型](https://web.archive.org/web/20240610221924id_/https://machinelearning.apple.com/research/introducing-apple-foundation-models) | 2024-06-11 | 规格协同约束了部署体积。分开两端词表、低位权重恢复与执行中按任务加载的适配器。3+2+3=8。 | 深入完成 | 仅报告 |
| [Apple Private Cloud Compute 可信请求路径](https://web.archive.org/web/20240610215404id_/https://security.apple.com/blog/private-cloud-compute/) | 2024-06-11 | 把节点软件身份、请求生命周期和可操作的管理权限拆开。仅审当期防御架构。3+2+3=8。 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [The Factorization Curse: Which Tokens You Predict Underlie the Reversal Curse and More](https://arxiv.org/html/2406.05183v1)

[原榜 New #11](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item11)，精确版 `2406.05183v1`。§§2.1–3.3、4 和 Tables 1–3/Figs.2–5 对照 AR、显式逆序、固定与多掩码比例。双向问答还要分开关系本身的逆映射、实体拆词和数据覆盖，WikiReversal 为受控知识任务；规划是合成 Star Graph 人口，非任意任务的模型等价。 仅报告。

### [The Unmet Promise of Synthetic Training Images: Using Retrieved Real Images Performs Better](https://arxiv.org/html/2406.05184v1)

[原榜 New #12](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item12)，精确版 `2406.05184v1`。§§3.1–3.3、4.1、5.1–5.3/Figs.2–5 在五项图像分类固定任务用 LAION-2B 真实检索比较来自其系谱的 Stable Diffusion 1.5 合成。样本量、类平衡、文本锚定和挑选路径会变；所测生成模型及检索域支持实证反侧，不说明任意数据合成弱。 仅报告。

### [DiffusionPID: Interpreting Diffusion via Partial Information Decomposition](https://arxiv.org/html/2406.05191v1)

[原榜 New #16](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item16)，精确版 `2406.05191v1`。§§3–4.7/Figs.2–6 对候选条件的去噪输出差构造冗余、独特和协同分量；性别／词义等受控切片和实际像素可视化分开读。采样与 estimator 不同会变，图中强度与相关不证明内部因果，安全仅作总体偏差观察。 仅报告。

### [Retrieval & Fine-Tuning for In-Context Tabular Models](https://arxiv.org/html/2406.05207v1)

[原榜 New #19](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item19)，精确版 `2406.05207v1`。§§2.2–2.4/4.1–4.4/Figs.2–6/Table 1 对 TabPFN、按 query 的 kNN 和共同微调，分开 95 个特定表格数据集类、大小及 AUC。成本包括每次检索、近似索引及任务微调；非全体任务等价数据或任意 RAG。 仅报告。

### [On Subjective Uncertainty Quantification and Calibration in Natural Language Generation](https://arxiv.org/html/2406.05213v1)

[原榜 New #23](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item23)，精确版 `2406.05213v1`。§§2.1–2.4/3.1–3.2 用任务相似性作为效用，分预测期望与真实条件下所得效用，也比较可用候选范围。开放问答和 ICL 翻译的代理指标不能直接互换；分数依赖候选生成、效用选择与真实参照。 仅报告。

### [GCAPS: GPU Context-Aware Preemptive Priority-based Scheduling for Real-Time Tasks](https://arxiv.org/html/2406.05221v1)

[原榜 New #25](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item25)，精确版 `2406.05221v1`。同作者前稿 [2401.16529v1](https://arxiv.org/html/2401.16529v1) §§V–VII 已有令 GPU 和 CPU 优先级可分开的驱动/IOCTL 路径、排程分析与 Jetson 测试。新稿 §6.2 和 §7/Figs.7–10 明列 Tegra 原生 TSG 时间片轮转的最坏干扰界，区分忙等、自挂起，并把 tsg_rr 放入同一组建模/实测条件。任务需求由 CUDA Samples 的执行时间评估给定，MORT 与 WCRT 各有语义；不推任意 GPU、驱动或 LLM 服务的 SLO。 仅报告。

### [CorDA: Context-Oriented Decomposition Adaptation of Large Language Models](https://arxiv.org/html/2406.05223v1)

[原榜 New #27](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item27)，精确版 `2406.05223v1`。§§3.2–3.4/Eqs.2–5/Fig.1 与 §§4.1–4.3/Tables 1–2。原版以激活二阶矩构造 WC 再逆映有效权重；知识保持用保留人口统计、训练尾部，instruction-preview 则取任务指令及回答统计的首部。扣除初始化同一 BA 后在数学上保初始权重，病态时正则。两类选择不能据局部谱当作训练后保留证书；LLaMA-2-7B/RoBERTa-base 的任务对照、各自训练人口与额外校准成本分别核。 整合 `TRAIN-LORA` [Ch30 初始化、缩放与因子优化的几何](../../../../books/part-04-training-system/30-lora.md#初始化缩放与因子优化的几何)。

### [Federated LoRA with Sparse Communication](https://arxiv.org/html/2406.05233v1)

[原榜 New #32](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item32)，精确版 `2406.05233v1`。§§3、4.1–4.5/Alg.1 固定 LoRA 骨干冻结，服务器广播稀疏适配权重、客户端可本地更新所有适配参数并用稀疏聚合界面。稀疏传输量、客户端实际显存和计算、轮数和异质数据结果分别验，隐私只限使用既有协议时另起保护条件。 仅报告。

### [VTrans: Accelerating Transformer Compression with Variational Information Bottleneck based Pruning](https://arxiv.org/html/2406.05276v1)

[原榜 New #49](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item49)，精确版 `2406.05276v1`。§§3.1–4.3、5.1–5.3 按混合组件找掩码、结构重写与蒸馏，在特定 BERT 和 LLaMA-2 路径比较模型尺寸、质量及作者测时。训练更新参数、仅未掩码权重在微调更新，各自有成本；受测规格的稀疏不能推硬件无损支援。 仅报告。

### [SuperPos-Prompt: Enhancing Soft Prompt Tuning of Language Models with Superposition of Multi Token Embeddings](https://arxiv.org/html/2406.05279v1)

[原榜 New #50](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item50)，精确版 `2406.05279v1`。§§2.1/3.1–3.4/4 在已有语言模型上将提示作为多个 token 向量的可训练叠加，分开初始化候选和权重优化。匹配训练数据、soft-prompt shape 及回看任务，低数据提升不保证任意语料，也不免已有 embedding 读取。 仅报告。

### [Scalable and Programmable Look-Up Table based Neural Acceleration (LUT-NA) for Extreme Energy Efficiency](https://arxiv.org/html/2406.05282v1)

[原榜 New #52](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item52)，精确版 `2406.05282v1`。§§III–V/Tables I–II 显式切 LUT 子表、复用累加并比较数字乘加与近似表，以固定 CNN 等模型和 CMOS 条件测面积、能耗代理及精度。4-bit 路径未在所有模型达到 baseline，近似实现、片上存储和工艺数值不可外推为现货吞吐。 仅报告。

### [LoCoCo: Dropping In Convolutions for Long Context Compression](https://arxiv.org/html/2406.05317v1)

[原榜 New #68](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item68)，精确版 `2406.05317v1`。§§3–5/Fig.1 对照对已有模型的 token 压缩和固定内存继续延长上下文；固定宽度的卷积重写与长程召回、显存和解码吞吐分开测。任务分布、训练代价和存活长度须一起保留，压缩率不能证明回忆等价。 仅报告。

### [Teaching-Assistant-in-the-Loop: Improving Knowledge Distillation from Imperfect Teacher Models in Low-Budget Scenarios](https://arxiv.org/html/2406.05322v1)

[原榜 New #70](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item70)，精确版 `2406.05322v1`。§§3–5/Tables 1、4 对普通蒸馏、引入助教的多个信号和分阶段训练做消融；只在指定 teacher/student 和数据预算验证。额外教师查询、教学样本及重复训练均付费，低成本未经同对照不推广。 仅报告。

### [Investigating and Addressing Hallucinations of LLMs in Tasks Involving Negation](https://arxiv.org/html/2406.05494v1)

[原榜 New #159](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item159)，精确版 `2406.05494v1`。§§3–4/Tables 1–4 分事实判定、约束生成和多选，语言形式、领域与代理判分会共同改变失败率；同一事实正负形式对照才是本项依据，不认证任意事实真值。 仅报告。

### [GrowOVER: How Can LLMs Adapt to Growing Real-World Knowledge?](https://arxiv.org/html/2406.05606v1)

[原榜 New #217](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item217)，精确版 `2406.05606v1`。§§3–5/Fig.2/Tables 1、4–5 从多月数据切片建立更新前后问题，分离 QA 与持续对话，按标签观察退步。外部提取、日期和真实事实变更须可追溯，单一月 F1 并不衡量服务更新完整性。 仅报告。

### [PaRa: Personalizing Text-to-Image Diffusion via Parameter Rank Reduction](https://arxiv.org/html/2406.05641v1)

[原榜 New #234](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item234)，精确版 `2406.05641v1`。§§3–4.5 对文本到图像的底座和选中参数作减秩适配，并比较概念与提示组合。原少样本、模型和指标限定结果；减少可训练参数不能直接证明更稳健的主体编辑或低在线费用。 仅报告。

### [Visual Prompt Tuning in Null Space for Continual Learning](https://arxiv.org/html/2406.05658v1)

[原榜 New #242](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item242)，精确版 `2406.05658v1`。§§4.1–4.4/5/Table 3 对序列任务的 prompt 更新做旧数据统计约束，与不约束的 sequential 和删组件对照。近似零空间、训练后分类器及未见旧样本的性能分开，静态约束不保证整网无遗忘。 仅报告。

### [MS-HuBERT: Mitigating Pre-training and Inference Mismatch in Masked Language Modelling methods for learning Speech Representations](https://arxiv.org/html/2406.05661v1)

[原榜 New #245](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item245)，精确版 `2406.05661v1`。§§2–4 对 HuBERT 预训练的遮挡输入和 downstream 未掩码状态，比较掩码/未掩码位置的监督与受测语音任务。掩码比例、特征层和解码器工作点不可作为通用训练速度或识别质量保障。 仅报告。

### [Flow of Reasoning: Efficient Training of LLM Policy with Divergent Thinking](https://arxiv.org/html/2406.05673v1)

[原榜 New #250](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item250)，精确版 `2406.05673v1`。§§3.2–3.3/4.1–4.2 在数学谜题等良性任务区分状态分枝、训练轨迹复用与额外搜索，分别读样本、调用及评价。合成题和选择过程不提供实际任务执行或通用因果保证。 仅报告。

### [SinkLoRA: Enhanced Efficiency and Chat Capabilities for Long-Context Large Language Models](https://arxiv.org/html/2406.05678v1)

[原榜 New #252](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item252)，精确版 `2406.05678v1`。§§3–4.3 对提示、训练窗口和 sink 的受限配置分别检查长文与多轮表现，保参数、可见上下文和推理不同的成本。保留在窗口外的聚合信号不等全历史信息可检索。 仅报告。

### [VillagerAgent: A Graph-Based Multi-Agent Framework for Coordinating Complex Task Dependencies in Minecraft](https://arxiv.org/html/2406.05720v1)

[原榜 New #274](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item274)，精确版 `2406.05720v1`。§§2–4/Fig.4 将任务分解、依赖 DAG、可接续状态与 Agent 的执行范围分开比较；游戏内模型与观察人口是边界。预测的图、状态确认与真实权限独立，保正常游戏模拟而无外部执行。 仅报告。

### [Gentle-CLIP: Exploring Aligned Semantic In Low-Quality Multimodal Data With Soft Alignment](https://arxiv.org/html/2406.05766v1)

[原榜 New #294](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item294)，精确版 `2406.05766v1`。§§3.1–3.2/4.1–4.5 在指定图像文字数据中软对齐，比较采样和各个组件。代理语义对齐、训练数据量、零样本及检索指标各有边界，不推出低质配对可随意上量。 仅报告。

### [MLCM: Multistep Consistency Distillation of Latent Diffusion Model](https://arxiv.org/html/2406.05768v1)

[原榜 New #295](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item295)，精确版 `2406.05768v1`。§§3–4.2/Table 1/Figs.1–3 保 SDXL-base、指定步数、分辨率与各质量读数，比较多步 latent consistency 的训练和生成。可用采样步点和真实图像统计限制结论，不以局部 FID 认证任意 prompt、设备或同阶性能。 仅报告。

### [OD-DETR: Online Distillation for Stabilizing Training of Detection Transformer](https://arxiv.org/html/2406.05791v1)

[原榜 New #303](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item303)，精确版 `2406.05791v1`。§§3.2–3.3/4.3 的匹配蒸馏与预测蒸馏分别加到同检测模型，比较低质量匹配权重和辅助分支。边际改进限 COCO、匹配器和训练时长，EMA 及部署都各有成本。 仅报告。

### [RE-RAG: Improving Open-Domain QA Performance and Interpretability with Relevance Estimator in Retrieval-Augmented Generation](https://arxiv.org/html/2406.05794v1)

[原榜 New #304](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item304)，精确版 `2406.05794v1`。§§2.2–2.3/3–5.5 将段落相关的估计与生成耦合，比较检索深度、回答/置信及消融。弱标和方案使用的检索人口会影响相关度解读，生成器正确不认证证据段完整。 仅报告。

### [Do Prompts Really Prompt? Exploring the Prompt Understanding Capability of Whisper](https://arxiv.org/html/2406.05806v1)

[原榜 New #310](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item310)，精确版 `2406.05806v1`。§§3–5 以指定 Whisper、声音和提示类型比较正常识别与语言任务，区分向某种词面倾斜和执行任意命令。固定采样和可见语言不构成开放域控制或真转录保证。 仅报告。

### [Unified Text-to-Image Generation and Retrieval](https://arxiv.org/html/2406.05814v1)

[原榜 New #315](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item315)，精确版 `2406.05814v1`。§§3–5.4/Figs.2、5–6 区别真实照片检索与新视觉生成，在 TIGeR-Bench 的知识/创作人口比较。候选库、模型和过滤代价限制收益，输出相似不能代替来源/事实验证。 仅报告。

### [Attention as a Hypernetwork](https://arxiv.org/html/2406.05816v1)

[原榜 New #317](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item317)，精确版 `2406.05816v1`。§§2–4.1 比对 attention 的条件化线性路径和受控输入，区分对激活的恒等式、替代参数化和任务对照。不能移植成所有层与归一结构的因果解释；训练配置与可表达权重必须显式说清。 仅报告。

### [Distributional Preference Alignment of LLMs via Optimal Transport](https://arxiv.org/html/2406.05882v1)

[原榜 New #346](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item346)，精确版 `2406.05882v1`。§§3–5/Tables 3–5 将分布的随机占优目标松弛到经验排序和 assignment，用固定模型及 UltraFeedback 等验证。有序样本的贡献和选取条件/成本都随 batch 改变，胜率和局部 preference 不自动表现相同。 仅报告。

### [Information Theoretic Guarantees For Policy Alignment In Large Language Models](https://arxiv.org/html/2406.05883v1)

[原榜 New #347](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item347)，精确版 `2406.05883v1`。§§2–4 区分 reward 优化、受约束的参考偏离与有条件的信息理论界；依赖原文对支持、估计与责任的条件，不把可证明边界当一般在线模型风险。 仅报告。

### [Why Don't Prompt-Based Fairness Metrics Correlate?](https://arxiv.org/html/2406.05918v1)

[原榜 New #364](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item364)，精确版 `2406.05918v1`。§§5–6 对照不同 prompt-based 指标及 CAIRO 的同样任务，指标相关性随构造、数据与模型改变。分组代理与匿名评分不能外推个体或普遍公平。 仅报告。

### [Hello Again! LLM-powered Personalized Agent for Long-term Dialogue](https://arxiv.org/html/2406.05925v1)

[原榜 New #367](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item367)，精确版 `2406.05925v1`。§§2.2.1–2.2.2/3.3–3.6/Tables 1–2 分开长期画像及短时上下文，比较相关记忆与对话分数。固定 MSC/CC 人群、召回及标注限制结果，与可信身份的真实数据存储管理分开。 仅报告。

### [Safety Alignment Should Be Made More Than Just a Few Tokens Deep](https://arxiv.org/html/2406.05946v1)

[原榜 New #380](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item380)，精确版 `2406.05946v1`。§§3.1–3.2/4.1–4.2 在固定防御评价中，对照输出范围上的约束与同模型任务表现。样本、模型和细化训练共同影响截面；仅记录稳健性测量的变化，不采测试构造、攻击或规避办法。 仅报告。

### [Turbo Sparse: Achieving LLM SOTA Performance with Minimal Activated Parameters](https://arxiv.org/html/2406.05955v1)

[原榜 New #387](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item387)，精确版 `2406.05955v1`。§§3–6 从训练激活对照到 Turbo 稀疏模型、专家内外分别比较。开放权重选择、质量与活跃密度依赖模型配方和选择器；实测需要同输出约束、载入成本和支持该路径的设备。 仅报告。

### [ShiftAddLLM: Accelerating Pretrained LLMs via Post-Training Multiplication-Less Reparameterization](https://arxiv.org/html/2406.05981v1)

[原榜 New #398](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item398)，精确版 `2406.05981v1`。§§4.1–4.3、5.1–5.3/Figs.1–2 对权重重参数化与激活相关代理，区分较低 bit 和实际 shift/add/LUT 映射。数据校准、布局与 kernel 台架有限；速度/误差受模型精度、量化设置和数据集，不能由乘法减少推出普遍吞吐。 仅报告。

### [RepoQA: Evaluating Long Context Code Understanding](https://arxiv.org/html/2406.06025v1)

[原榜 New #416](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item416)，精确版 `2406.06025v1`。原 RepoQA 首版 Searching Needle Function，按不同仓、语言、函数位置和任务提示做定位。评测只用公开良性代码检索，位置命中与代码生成、补丁正确性或业务任务执行不同。 仅报告。

### [Efficient k-Nearest-Neighbor Machine Translation with Dynamic Retrieval](https://arxiv.org/html/2406.06073v1)

[原榜 New #447](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item447)，精确版 `2406.06073v1`。§§3–5.6 对 kNN-MT 比较动态检索量、多个 domain 和已压缩 datastore。打分、检索总耗时和 BLEU 各有上下限；语料变化后需验证重新索引和错误词频。 仅报告。

### [StreamAtt: Direct Streaming Speech-to-Text Translation with Attention-based Audio History Selection](https://arxiv.org/html/2406.06097v1)

[原榜 New #457](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item457)，精确版 `2406.06097v1`。§§4–6/Table 1 的受控流式翻译使用受限音频历史，测试等待时间、翻译准确及输入域。受测语言分布与延迟指标不同，较短条件并不认证任意流媒体始终无丢信息。 仅报告。

### [Recurrent Context Compression: Efficiently Expanding the Context Window of LLM](https://arxiv.org/html/2406.06110v1)

[原榜 New #466](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item466)，精确版 `2406.06110v1`。§§3.1–3.3/4.2–4.3/Fig.3/Tables 2、4 把已到达的文本块编码成状态输入，再比较重建、passkey 和 LongBench 等任务。固定状态大小与扩展长度并不意味着任意历史逐 token 保真，训练分布和循环错误需复核。 仅报告。

### [Enhancing Long-Term Memory using Hierarchical Aggregate Tree for Retrieval Augmented Generation](https://arxiv.org/html/2406.06124v1)

[原榜 New #470](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item470)，精确版 `2406.06124v1`。§§2–4/Fig.2/Tables 2、4 比固定 memory length 下的分层聚合与不同遍历，评估对话所获信息。受测短历史/聚合规则不能保证事实溯源、关联周期或任意数据库可迁移。 仅报告。

### [Stronger, Faster, and Cheaper Log Parsing with LLMs](https://arxiv.org/html/2406.06156v1)

[原榜 New #491](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item491)，精确版 `2406.06156v1`。§§4–6.4/Tables 3–4 在具名正常日志的模板解析中比较采样和组件差异，分开字段/模板和整条解析指标。系统版本、模板漂移与成本是证据边界，不研究入侵或攻击。 仅报告。

### [PAC-Bayes Analysis for Recalibration in Classification](https://arxiv.org/html/2406.06227v1)

[原榜 New #517](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item517)，精确版 `2406.06227v1`。§3.1–3.3/Theorems 2–4、§4/Corollary 1、§6/Fig.1/Table 1。原 PAC-Bayes 推导以独立先验、平滑条件和同规模抽样为限，将有限 ECE 桶的偏差项与样本泛化、后验 KL 分开。top-label 与全概率向量的维度/桶选择不同。MNIST/CIFAR-100 对温度与 GP、KL 和 ECE 差额噪声各自实测，GP 分支并不总胜温度，不能由固定 ECE 外推任意概率可靠性。 仅报告。

### [PowerInfer-2: Fast Large Language Model Inference on a Smartphone](https://arxiv.org/html/2406.06282v1)

[原榜 New #539](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item539)，精确版 `2406.06282v1`。[当窗原作者站点回放](https://web.archive.org/web/20240611061032id_/https://powerinfer.ai/v2/)在 06:10:32Z 可读，保 06-03 字段及同族论文链接，原页只有高层异构和流水线说明。§§2.2–2.3、3.1、4.1–4.4、5–7/Figs.2–4 给出 NPU 主导的 prefill、CPU 主导的 decode 和簇级软硬件放置。在作者 Llama-7B 例，4-bit 8KB bundle 首读含 Gate 的 4KB，真实 Gate 激活非零才读余段。未量化 24KB bundle 的一次读为另一配置。比较要计介质块粒度、Gate 预测错漏、缓存有效命中与 CPU 重叠，不横推到不同布局设备、任意吞吐或已有 PowerInfer。 整合 `INFER-GPU-MEMORY` [Ch54 移动权重与外存读策略](../../../../books/part-05-inference-system/54-gpu-memory.md#expert-是另一种按需物化单位)。

### [Symmetric Dot-Product Attention for Efficient Training of BERT Language Models](https://arxiv.org/html/2406.06366v1)

[原榜 New #578](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item578)，精确版 `2406.06366v1`。§§3–5 分开 BERT 预训练、GLUE 适配及不同进度的评价。保证的对称只在原 score 几何与参数约束内，mask/softmax 的方向及 decoder 工作不同；实测硬件、优化配置和任务准确不外推。 仅报告。

### [Low-Rank Quantization-Aware Training for LLMs](https://arxiv.org/html/2406.06385v1)

[原榜 New #589](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item589)，精确版 `2406.06385v1`。§§3–4/Fig.1/Tables 1、3 区分冻结基座和尺度处的低秩更新与 full-model QAT。训练 footprint、反量化/重标、量化范围和导出时更新保持要分别计；作者 LLaMA-2 的 W4 per-channel 不能给全部部署算子吞吐或相同轨迹。 仅报告。

### [Should We Fine-Tune or RAG? Evaluating Different Techniques to Adapt LLMs for Dialogue](https://arxiv.org/html/2406.06399v1)

[原榜 New #594](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item594)，精确版 `2406.06399v1`。§§3–4.3 在指定对话实验测检索与微调的语义/文风，对负面人评另分类型。作者基座、外部数据和评价人口限定对未来工作有效，系统延迟、更新频率及证据质量仍需核。 仅报告。

### [An Improved Empirical Fisher Approximation for Natural Gradient Descent](https://arxiv.org/html/2406.06420v1)

[原榜 New #604](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item604)，精确版 `2406.06420v1`。§§4–6 的近似算法与收敛分析分开，实际比较受目标光滑、样本和模型规模限制。二阶矩近似与曲率的身份决定更新，理论率不直接移植到每日不平稳语言模型训练。 仅报告。

### [Margin-aware Preference Optimization for Aligning Diffusion Models without Reference](https://arxiv.org/html/2406.06424v1)

[原榜 New #607](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item607)，精确版 `2406.06424v1`。§§3.1–3.2/4 在不同参考条件对齐风格和作者安全代理。只取受测总体评判与模型质量，不能把单一 margin 比较外推为其他生成器或风险保证。 仅报告。

### [LLM Dataset Inference: Did you train on my dataset?](https://arxiv.org/html/2406.06443v1)

[原榜 New #616](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item616)，精确版 `2406.06443v1`。§§5.2–5.4/Figs.5–6 在作者受控数据、样本量和模型大小条件下，评估群组层统计可分性。结果依独立参照数据与报告阈值，不提供具体训练样本、访问权限或未测分布的确证。仅取防御审计含义。 仅报告。

### [Evaluating the Retrieval Component in LLM-Based Question Answering Systems](https://arxiv.org/html/2406.06458v1)

[原榜 New #624](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item624)，精确版 `2406.06458v1`。§§2–4.2 建立候选与参考答案的不同检查，比较系统组合结果。受控问答的检索评估、生成器利用与成本各有条件，披露检索覆盖范围而不把最终答案作为全证据替代。 仅报告。

### [Reasoning in Token Economies: Budget-Aware Evaluation of LLM Reasoning Strategies](https://arxiv.org/html/2406.06461v1)

[原榜 New #627](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item627)，精确版 `2406.06461v1`。§§3–5.3/Table 2 在规定推理任务分各方法的预算、解题读出与自评控制。额外采样、验证器和长输出都在合同内，不以某工作点的均值声称普遍费用或答对保证。 仅报告。

### [When is Multicalibration Post-Processing Necessary?](https://arxiv.org/html/2406.06487v1)

[原榜 New #645](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item645)，精确版 `2406.06487v1`。§§2.1–2.2、3–5.1/Observations 1–5 及表格附录以预定义群组的最差 smECE、普通 ECE 和整体准确率分别比较。Bank Marketing 等良性表格人口和固定划分中，已有校准的 ERM 未必从 HKRR/HJZ 获益；普通校准可接近某些工作点，调增留出份额会减少主模型训练量，有不同最优。只保评估成本和负面证据，不将受测群组、模型和结果外推给个人或医疗、其他部署。 仅报告。

### [Autoregressive Model Beats Diffusion: Llama for Scalable Image Generation](https://arxiv.org/html/2406.06525v1)

[原榜 New #664](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item664)，精确版 `2406.06525v1`。§§2–3 与图像 token 重建、class-conditioned 及文本条件结果分开。相近评估模型、分辨率和训练数据不是从模型名称自动得到；采样步、KV、推理开销和 FID 不可并成“自回归必优于扩散”。 仅报告。

### [Autoregressive Diffusion Transformer for Text-to-Speech Synthesis](https://arxiv.org/html/2406.05551v1)

[原榜 Cross #704](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item704)，精确版 `2406.05551v1`。§§3–4 在原训练语料和 TTS 设置比较 AR segment 条件及 diffusion／flow matching 生成。延迟和质量在作者给定采样与 vocoder 下观察；模型真实对话、音频授权和设备资源独立。 仅报告。

### [MHS-VM: Multi-Head Scanning in Parallel Subspaces for Vision Mamba](https://arxiv.org/html/2406.05992v1)

[原榜 Cross #736](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item736)，精确版 `2406.05992v1`。§§3–4.2/Tables 1–4 以图像模型对照 head 数、projection 与扫描配置。工作点受图像尺寸、token 顺序、算子和设备形状限制，参数量不能证明线上并行、容量或时延净省。 仅报告。

### [Distribution-Free Predictive Inference under Unknown Temporal Drift](https://arxiv.org/html/2406.06516v1)

[原榜 Cross #765](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item765)，精确版 `2406.06516v1`。§§3–5 分开漂移下的覆盖推导、时间适配和指定数值实验。有限窗口、反馈可用性及覆盖的平均 vs 局部区分清楚，无现网任务的实测授权或普适漂移免重校准。 仅报告。

### [DAPR: A Benchmark on Document-Aware Passage Retrieval](https://arxiv.org/html/2305.13915v4)

[原榜 Replacement #834](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item834)，精确版 `2305.13915v4`。v3 已有问题—片段错误类型、文档标题及 recall@100。v4 App.D/Table 7 用可读长上下文的 JinaV2 作补充，在 NQ 训练与测试条件下和已知片段检索器对照。带入更多文档 token 不等逐个更深证据已被读出，数据、前缀与预算是增量的边界。 [前版](https://arxiv.org/html/2305.13915v3)。 仅报告。

### [ZSC-Eval: An Evaluation Toolkit and Benchmark for Multi-agent Zero-shot Coordination](https://arxiv.org/html/2310.05208v2)

[原榜 Replacement #888](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item888)，精确版 `2310.05208v2`。v1 已有按行为分布选伙伴、Overcooked 与人类代理；v2 §5/Table 3 添加受控多人足球 GRF 中伙伴及团队配方的比较，保人数和选择。结果依合理伙伴类别、任务与评分人口，不能扩到任意人机协作或现实行动。 [前版](https://arxiv.org/html/2310.05208v1)。 仅报告。

### [Extreme Compression of Large Language Models via Additive Quantization](https://arxiv.org/html/2401.06118v3)

[原榜 Replacement #964](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item964)，精确版 `2401.06118v3`。v2 已有 2-bit Mixtral、格组编码和块级对照。v3 §4/Table 4、App.A/F.1 对 end-to-end 调整后的 Llama2 与 QuIP# 对照，Mixtral Appendix Table 11 补 3/4 bit，作者 reporting 需要保各工作点。量化准备、全模型调校和矩阵-vector 测时不能共用分母，不能推出所有同内存档同质量。 [前版](https://arxiv.org/html/2401.06118v2)。 仅报告。

### [MAGDi: Structured Distillation of Multi-Agent Interaction Graphs Improves Reasoning in Smaller Language Models](https://arxiv.org/html/2402.01620v2)

[原榜 Replacement #988](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item988)，精确版 `2402.01620v2`。v1 已有图式多教师蒸馏、OOD 和 student scale。v2 Tables 3、6 及 Appendix Table 11 进一步拆单/多教师及有向图结构与全连接对照。良性推理任务中，教师调用、图密度和学生容量共付，边使得分变化不证明推理因果或社会行为。 [前版](https://arxiv.org/html/2402.01620v1)。 仅报告。

### [BRAIn: Bayesian Reward-conditioned Amortized Inference for natural language generation from feedback](https://arxiv.org/html/2402.02479v2)

[原榜 Replacement #994](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item994)，精确版 `2402.02479v2`。v1 已有偏好和去 softmax 等基线；v2 §6/Fig.3/Table 3 对 GDC、GDC++ 与 BRAIn 的实测梯度方差、self-normalized baseline 及效果报告。采样数、奖励模型与数据绑定，方差较低不直接保证高质量或任意 ref policy 下公平。 [前版](https://arxiv.org/html/2402.02479v1)。 仅报告。

### [AttnLRP: Attention-Aware Layer-Wise Relevance Propagation for Transformers](https://arxiv.org/html/2402.05602v2)

[原榜 Replacement #1002](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item1002)，精确版 `2402.05602v2`。v1 已有 LRP、ViT-B 复合与扰动实验。v2 Appendix A.2 Remarks 及 B.6 比保守传播在 normalization／线性化和符号条件下的取舍，以及 ViT-L 更大骨干的 ImageNet 扰动表。代理标签、改动张量和具体骨干限制归因，不将 heatmap 表述为机制真值。 [前版](https://arxiv.org/html/2402.05602v1)。 仅报告。

### [ClashEval: Quantifying the tug-of-war between an LLM's internal prior and external evidence](https://arxiv.org/html/2404.10198v2)

[原榜 Replacement #1135](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item1135)，精确版 `2404.10198v2`。v1 已有 RAG 证据偏好与偏离程度曲线。v2 Tables 2–4、Figs.3–5 增对先验或上下文哪一侧有正确答案的条件化评估，并给有无 token 概率的模型各自口径。仅用于良性证据冲突与错误归因，公开材料受控条件不证明线上来源可信。 [前版](https://arxiv.org/html/2404.10198v1)。 仅报告。

### [When to Trust LLMs: Aligning Confidence with Response Quality](https://arxiv.org/html/2404.17287v2)

[原榜 Replacement #1146](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item1146)，精确版 `2404.17287v2`。v1 Tables 1–2 仅给 LLaMA2-7B/13B。v2 Tables 1–2 插入 Zephyr、Mistral 与新增模型对照，保任务、发声置信档及对照评分。评价是两个人口的代理，不能给没有不确定性字段的模型直接推真实风险。 [前版](https://arxiv.org/html/2404.17287v1)。 仅报告。

### [Efficient LLM Comparative Assessment: a Product of Experts Framework for Pairwise Comparisons](https://arxiv.org/html/2405.05894v2)

[原榜 Replacement #1165](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item1165)，精确版 `2405.05894v2`。v1 已有 SummEval、对话与打分概率曲线。v2 §5/Figs.3–4 与原表补非对称输入方向对照、更多语料/指标工作点，实际比较数分随机/选边。受测与标注者对应关系改变会改变排名，不能从一个聚合估计推其准确、公平或通用于任意 judge。 [前版](https://arxiv.org/html/2405.05894v1)。 仅报告。

### [Enhancing Visual-Language Modality Alignment in Large Vision Language Models via Self-Improvement](https://arxiv.org/html/2405.15973v3)

[原榜 Replacement #1197](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item1197)，精确版 `2405.15973v3`。v2 已有 LLaVA-1.5 视觉任务、幻觉与温度对照。v3 Tables 5、7–9 分开 epoch 和 13B 多轮迭代，不等价改动数据规模。仅取良性评价维度，采用剂量或更长训练不能保证任意底座无退化。 [前版](https://arxiv.org/html/2405.15973v2)。 仅报告。

### [One Token Can Help! Learning Scalable and Pluggable Virtual Tokens for Retrieval-Augmented Large Language Models](https://arxiv.org/html/2405.19670v3)

[原榜 Replacement #1217](https://web.archive.org/web/20240611040918id_/https://arxiv.org/list/cs/new#item1217)，精确版 `2405.19670v3`。v2 已有 pooled virtual token 及九个 QA／混合训练数据。v3 §实验 Table 2 与 Appendices A/B/C 说明不同任务和初始化使用位置，保训练/接入路径与复用条件。一个增长的向量接口不能保证完整保留外部原件、问答任务或真实缓存与计算节省。 [前版](https://arxiv.org/html/2405.19670v2)。 仅报告。

### [Qwen2 #527](https://github.com/QwenLM/Qwen3/pull/527)

[精确差分](https://patch-diff.githubusercontent.com/raw/QwenLM/Qwen3/pull/527.patch)显示 07:10:26Z 开放、09:07:11Z 合并。当固定为作者 vLLM BF16 TP2，单提示 benchmark 在输入 1／6144／14336／30720 token 分别报 31.44／31.77／21.25／20.24 tokens/s。另一个合成吞吐表固定 1000 输入、100 输出 token，100／1000 是请求总量。32B dense 的 6.68／7.99 req/s 高于所测 57B-A14B 的 4.81／5.18，表中两个档位不支持正文中较大批时 MoE 更快的概括。并发、kernel、模型条件不能由此隔离。旧 Transformers BF16/GPTQ 内容改名称，后续翻译保同数。 仅报告。

### [Core ML Tools 8.0b1](https://github.com/apple/coremltools/releases/tag/8.0b1)

GitHub beta 06-10 19:09:51Z、[PyPI 首文件](https://pypi.org/project/coremltools/8.0b1/)19:22:13.655251Z 都在北京时间 06-11。[标签 utils.py](https://github.com/apple/coremltools/blob/8.0b1/coremltools/models/utils.py#L1367-L1650)分别标识源函数与目标函数名，导出时要求显式设置存在的 default、去重相同常量，规格至少 iOS 18 并取源模型规格上界；[标签 model.py](https://github.com/apple/coremltools/blob/8.0b1/coremltools/models/model.py)保加载时的选定函数。相同常量落同一资产存储，与实机并发加载、计算缓存共享、状态实例隔离分别验。State Type 的转换及 runtime 状态是独立接口；发布文档的实验性 torch.export、联合压缩和 GPTQ 的列明问题使转换结果需要按 backend 和部署目标回归。 仅报告。

### [Apple Foundation Models 端侧与服务模型](https://web.archive.org/web/20240610221924id_/https://machinelearning.apple.com/research/introducing-apple-foundation-models)

同次 WWDC 公告和 06-10T22:19:24Z 作者原回放均在北京时间 06-11。这份原文的 Optimization、Model Adaptation/Fig.2、Performance 区分端侧 49K 与服务 100K 词表；二者都用 GQA 和共享输入/输出 embedding 以减少重复映射。端侧文中按 2/4-bit palettization 混合，平均约 3.5 bits-per-weight，训练期有准确率恢复适配器；用途相关的 16-bit 附载与权重本体是不同项，3B 端模型的 rank 16 适配器在作者例子需数十 MB。iPhone 15 Pro 的约 0.6ms/提示 token 与 30 token/s 是作者在启用 speculation 之前的条件化观察，前者不是整请求 TTFT。不将所有设备、语言、部署或量化配置作同一保证。 仅报告。

### [Apple Private Cloud Compute 可信请求路径](https://web.archive.org/web/20240610215404id_/https://security.apple.com/blog/private-cloud-compute/)

06-10T21:54:04Z 同期作者原页处于北京时间 06-11。按 Designing PCC、Introducing nodes、No privileged runtime access、Verifiable transparency 取证：设备仅向验证过运行获准软件的节点发请求，个人数据只用于当次处理；普通远程交互管理面缺席，节点外只允许预定义、结构化且经审核的日志/指标。发布生产软件镜像与对应公开透明记录是当时的计划与验证合同，正文在 beta 前；不把作者将来承诺写成当日已审计上线，也不对任何绕过、侧信道或公有云配置提出方法。 仅报告。

## 5. 缺口与下一步

以下为本窗终态保留项和窗外交接，所缺证据不用于正面证据、Books 或无遗漏断言。获得指定原件后，仅重开相应条目。

- 本窗研究入口可恢复范围。Anthropic、Google、Meta FAIR、Moonshot、Z.ai、字节 Seed、Baidu 和 MiniMax 的同期完整日目录未复原，具体边界在 §2 和来源回执。仅当有原窗口同期可读正文、官方完整日目录，或带明确公开日期的具名原件时定点重开；CDX 缺页不等当日无发布。
- Meta Cookbook `34e43a558b5263647160d3599e819a3809ede6ad` 是 [#411](https://github.com/meta-llama/llama-cookbook/pull/411)合入前的分支删除，最终 PR 增 H2O 摘要程序、不含该 needle 工具，主干合入的 UTC 时刻为 06-18 00:07:07。该中间提交在本窗首次公开的时间未证，原 API 次页限频。仅在有含此 SHA 的公有分支事件时重开历史中间状态；不作主线工具撤回。PowerInfer-2 站点 06-03 字段与可核 06-11 原回放分别记录。本 report 采用 §4.3 的新技术细节，只有证明较早已公开同一细节的同期原件才改变归属。
- OpenAI 与 Apple 的合作原文在本窗可读，当前 RSS 的 06-10 11:55 GMT 在本窗之前，文章组件 18:52Z 及同期 WWDC 角色在本窗内；首公开分钟或另有早公开的原证未解决。该合作只作来源角色，不重复算独立机制。
- ARM `2406.07537v1`、TiTok `2406.07550v1` 为 Seed 目录日期的具名边界，首次可核 arXiv 提交落在 17:58:34Z、17:59:56Z，均过本窗尾。等的是相同方法早期可读原文公开事件，目录日期或仓库创建不能升级该角色。按实际下一窗的公告另审。
- 腾讯混元全源、可识别同一材料及之前明确停下的 Google OpenReview 同身份保持停止。只按原停止条件恢复。所用 OAI 响应实际截于正文中，原榜和 DOI 旁证已完整；不把 OAI 的局部响应推算为总量或未发布结论。

## 6. 复核

复核者：/root（独立于本日报作者）

结论：通过

- 核两个 4,059,627 B 原榜 SHA256 `38e5ccc877a4…` 与 Wednesday 相邻日期控制，Tuesday 三组 666/99/568、共 1,333 唯一身份；核 DataCite 的 10 个有记录页与 OAI 只复原 535 个完整记录的边界。复核 71 项候选证据与 Books 条件，分组 53 New、3 Cross、11 Replacement、4 工程，37 深入和 34 标准。对剩余排除按来源、项目范围及同版本理由抽检，包括机构的定位样本与 New #31、#198、#209、#210、#332、#338、#553 及 Replacement #775、#782、#825、#893、#913、#1031、#1054、#1195、#1259。原榜的无关分类条目不逐篇深审。
- 复核 Qwen #527 的请求总量与 Gen/SLO 边界、Core ML Tools beta 的 8.0b1 加载、Apple 同期模型和 PCC 原文、OpenAI 合作不同时间字段；补入 N517 ECE 再校准的有限假设与 N645 组误差和准确率的反侧，回读各自精确 v1。首次公开的原件、作者后到目录与本窗口技术增量分别处理。
- Ch30 `TRAIN-LORA` 写前、实际写后均由 /root 独立通过。新增 CorDA 校准人口、方向与符号边界。写前 `73227cbcea890d6f1f84ab046a2b9463cfb26e51f1b85fd34f5384a16cf0852f`，实际 `2d69662b03d1ddde5b05d0c95418be5417a00730358ade922f2a27c06321a1fa`，原索引 `2837561e770a267c49b6b16a90b32468d7e941cb`。
- Ch54 `INFER-GPU-MEMORY` 写前、实际写后均由 /root 独立通过。新增 PowerInfer-2 受限配置的分段读、准入条件和退路。写前 `439ce38d65c12ed31c28771b5ff26298dd6ccdcc03ede59202aab6791c7e4bf7`，实际 `12b671d45c74a88559062c46e3ec6767d2d03d5c96ee31befba3b2c62d445a4b`，原索引 `a9db98d3bbf476a0d082ae65ba53090ae77e9291`。
- 复查实际 Ch30/Ch54 原段仍存在，当前 Ch54 后续相邻改动保留。V3 格式、日期与 71 组报告证据配对、Markdown 本地引用、工作树及暂存区 whitespace 均通过。
