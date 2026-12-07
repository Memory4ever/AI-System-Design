# Daily Research — 2024-10-19

**规范：** V3
**窗口：** 2024-10-18 ～ 2024-10-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:40:30+08:00

## 1. 结论

- **训练布局。** Malleus 用同一逻辑分片对齐不同 TP 宽度，在旧布局仍训练时计算新计划。跨布局迁移和不可用状态的 checkpoint 恢复各有成本。Ch40 补入这条责任链。
- **表示与推理预算。** Janus 让理解与图像生成走不同视觉编码、共享因果主干。SeerAttention 在预填充选择计算块，SimLayerKV 在部分层实际裁缓存，AsymKV 改的是 K/V 的精度。三者的节省对象不同，质量均在各自的模型、kernel 与任务上核对。
- **发布。** Chat Completions 增加普通请求的音频路径，Spirit LM 的 Expressive 工件更换风格编码器。两项延续既有家族。H2OVL 的 10-18 技术稿提供作者实验细节，早于本窗的权重发布另记。MovieGenBench 向既有论文的音频评测交付两份可按样本配对的 prompt 文件。
- 本窗原榜 959 个位置，571 New、67 Cross、321 Replacement。首次精确版使用 109 项，新旧精确版本差分采用 18 项，机构交付/版本另 6 个家族，同源不重复计数。合计 133 家族，31 深入、101 标准、1 已关闭。Books 1 项整合、5 项已有覆盖，其余按具体证据限于报告。四项近界判断经独立抽检后按原始技术证据恢复。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 2024 条目 170，10-17 o1 说明落窗前；[API 10 月日志](https://developers.openai.com/api/docs/changelog) 10-01、10-17、10-30，定点核作者音频预览首帖。 | 已检查 | 历史接口变化由首帖确定到本日，未实测 API。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 与 [API 日志](https://docs.anthropic.com/en/release-notes/api) 10-08→10-22；[同期近邻存档](https://web.archive.org/web/20241008204154id_/https://www.anthropic.com/news) 最晚只核到 10-08。 | 受阻 | 当前日期切片无本窗 API 新行，缺目标日 Research／News 原档。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/) 10-14/10-09/09-26 具名条目、[Google Research 2024](https://research.google/pubs/?category=2024)、[2024 技术博客](https://research.google/blog/?category=2024)及 [Vertex 10-18](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_18_2024) 10-09～10-22；Gemini changelog 返回的当前内容不作历史零命中。 | 受阻 | 405B GA 只记正式托管；完整科研日级索引未恢复，既有明确挑战继续停。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[官方博客 p10](https://ai.meta.com/blog/?page=10) 10-09/10-18/10-22、[工程博客 10 月](https://engineering.fb.com/2024/10/) 10-15→10-22；详审 [FAIR 10-18 汇总](https://ai.meta.com/blog/fair-news-segment-anything-2-1-meta-spirit-lm-layer-skip-salsa-lingua/) 的对应原件及[MovieGenBench 固定音频基准工件](https://github.com/facebookresearch/MovieGenBench/tree/005d3d6ee2bc460e548c426fe697aef7465ea003/benchmark)。 | 受阻 | 四项纳入发布/兼容；当期完整 Publications 无可读取日档，已遇到的工件授权墙停止。 |
| SRC-QWEN | [博客 p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/) 跨 09-19→11-12；定点 [72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main) 与 [AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main) 工件提交。 | 受阻 | 已读具名 11／8 条无本窗有效增量，完整当时工程日目录未恢复。 |
| SRC-DEEPSEEK | [入口](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/) 09-05→12-10、V2.5/Janus 制品。Janus 同族 exact v1 N558、HF 初始对象、公开 Git 活动合读。 | 受阻 | Janus 已证，完整历史研究索引未恢复。 |
| SRC-MOONSHOT | [Kimi 博客](https://platform.kimi.com/blog)、[发布日志](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04、[组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 本窗所查公开日期段无匹配研究/版本变化。 |
| SRC-TENCENT-HUNYUAN | 用户要求整源停止，未请求当窗源和已识别同身份。 | 受阻 | 仅在用户明确解除范围后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首屏／p2、[历史发布](https://docs.z.ai/release-notes/new-released)、[CogVideo PR](https://github.com/zai-org/CogVideo/pulls?q=is%3Apr+created%3A2024-10-17..2024-10-18) 及 GLM-4 同时段打开、合入、主支日期切片。 | 受阻 | Cog #432 新开实际在下一北京时间日且仅文档；缺完整研究日档。历史宽 API 限流停点仍在。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)、[2024 年论文分组](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)，US locale 论文 0→20→40，博客 0→20。 | 受阻 | 实取论文 47 / 博文 2，声明 52/31；论文北京时间最近 10-10、10-22。不可用空页推断历史全覆盖。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[仓库发布](https://github.com/PaddlePaddle/ERNIE/releases)、[千帆具日表](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 2024-10-11→10-29 与历史主分支切片。 | 受阻 | 2026-10-18 的表行不属于 2024；2024 研究旧日目录缺。 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://mimo.xiaomi.com/)、[作者组织](https://github.com/XiaomiMiMo)及 [首稿](https://arxiv.org/abs/2505.07608v1) 所见后续成立。 | 不适用 | 登记的 MiMo 研究入口与家族当时尚不存在。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、技术站与同作者组织；双语 news 接口 p8→p9→p10 实得各 6/5/0，p9 已末页。 | 受阻 | 中文在 10-23 停，英文尾部到 2025-02-09；现在流不覆盖目标日。当期其它具名旧文/制品若可读再核。 |
| SRC-ARXIV | [实际 Friday 原榜](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new) 原页 959 个位置（571 New / 67 Cross / 321 Replacement），归档重定向两次字节一致；[DataCite](https://api.datacite.org/dois?client-id=arxiv.content) UTC 16:00→16:00 注册三页 1000/73/0，等身份交叉。 | 已检查 | 直接原榜与 DOI 记录各有角色。Tactile Skin PDF 路径及若干已对读小修订见侧记。 |
| 表外：[H2O.ai](https://h2o.ai/company/press-media/2024/h2o-ai-launches-new-multimodal-foundation-models/) | 原榜 N442 触发，核公司当期公告、两模型原史，旧工件和本日技术稿角色分开。 | 已检查 | 仅核两档 H2OVL 同家族，不扩大其它工程项目。 |
| 补检：[GH Archive](https://www.gharchive.org/) | 定点 UTC 10-18 14/15/22/23 四小时，过滤 MovieGenBench、Lingua、LayerSkip、Janus、Spirit 和 MEXMA 公开 repo 事件。 | 已检查 | 只支持该事件是否已公开及早/晚界限，不能按部件或工件可见范围替代作者。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Chat Completions 音频预览接口](https://community.openai.com/t/audio-support-in-the-chat-completions-api/983234) | 2024-10-18 | 重要修订：同一底层语音模型增加以普通 Chat Completions 调用消费文字和音频的路径。不重复评分 | 深入完成 | 仅报告 · 早期实时会话和本次普通请求的不同交付面 |
| [Vertex AI Managed Llama 3.1 405B GA](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_18_2024) | 2024-10-18 | 对已有 405B 模型开放正式托管服务资格。1 + 1 + 1 = 3 | 已关闭 | 仅报告 · 产品服务状态 |
| [Meta Lingua 初始公开训练框架](https://github.com/facebookresearch/lingua/commit/575fb6eb378e29b87909516072d36c26e8d3c618) | 2024-10-18 | 把可更换的模型模块、分布式布局和可继续读取的数据状态交给独立训练接口。1 + 2 + 2 = 5 | 标准完成 | 仅报告 · 已有分布式状态概念的首个具体工具工作点 |
| [Spirit LM Expressive 首发工件](https://github.com/facebookresearch/spiritlm/blob/main/MODEL_CARD.md) | 2024-10-18 | 重要修订：作者发布 Expressive 的新 style tokenizer 工件及相应 codec 接口。不重复评分 | 深入完成 | 仅报告 · 发布变更关系限定在可读模型卡与已明示的原工具链 |
| [LayerSkip 合入 Llama 3.2 1B 兼容改动](https://github.com/facebookresearch/LayerSkip/pull/8) | 2024-10-18 | 重要修订：在较新 Transformers 上保持浅层提议、深层核验的 KV 缓存和掩码接口。不重复评分 | 深入完成 | 仅报告 · 依赖和缓存转换限具名实现 |
| [MovieGenBench 音频提示工件](https://github.com/facebookresearch/MovieGenBench/commit/005d3d6ee2bc460e548c426fe697aef7465ea003) | 2024-10-18 | 重要修订：既有音频评测交付两份可按样本 ID 对齐的输入文件。不重复评分。 | 深入完成 | 仅报告 · 支持配对复查，两个音频 prompt 也同时不同，不能作为仅有配乐变化的对照 |
| [Disaggregating Embedding Recommendation Systems with FlexEMR](https://arxiv.org/html/2410.12794v1) | 2024-10-18 | 拆开推荐排序网与 embedding table，按局部性削减远端 lookup。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 组件原型尚未证明整条推荐服务链的预算 |
| [Optimizing and Evaluating Enterprise Retrieval-Augmented Generation (RAG): A Content Design Perspective](https://arxiv.org/html/2410.12812v1) | 2024-10-18 | 内容生产者修改可检索依据，独立归因检索、生成和文档错误。1 + 2 + 2 = 5 | 标准完成 | 仅报告 · 单产品线文档运维观察 |
| [ChatVTG: Video Temporal Grounding via Chat with Video Dialogue Large Language Models](https://arxiv.org/html/2410.12813v1) | 2024-10-18 | 把视频候选由多粒度 caption 粗定位和局部时窗边界细化分责。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 无监督定位边界取决于预训练视频消费者 |
| [AVID: Adapting Video Diffusion Models to World Models](https://arxiv.org/html/2410.12822v1) | 2024-10-18 | 在冻结视频模型的中间去噪输出上叠加动作条件及门控残差。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 两个动作域限定适配证据 |
| [RecurFormer: Not All Transformer Heads Need Self-Attention](https://arxiv.org/html/2410.12850v1) | 2024-10-18 | 按近邻注意特征选择替换为递推状态的头并继续训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 混合架构受限替换和恢复训练 |
| [VibeCheck: Discover and Quantify Qualitative Differences in Large Language Models](https://arxiv.org/html/2410.12851v1) | 2024-10-18 | 可分模型对发现风格描述，再用独立比较度量区分度和偏好关系。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 作为配对评价诊断与现层共存 |
| [TPO: Aligning Large Language Models with Multi-branch & Multi-step Preference Trees](https://arxiv.org/html/2410.12854v1) | 2024-10-18 | 把同树同层的多分支有序偏好和多步骤反馈保进训练目标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 专用采样树的比较，保原偏好接口 |
| [Enhancing Long Context Performance in LLMs Through Inner Loop Query Mechanism](https://arxiv.org/html/2410.12859v1) | 2024-10-18 | 让推理中间发现产生下一轮跨摘要层次的检索问题。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 属迭代检索的一种操作点 |
| [Language Model Preference Evaluation with Multiple Weak Evaluators](https://arxiv.org/html/2410.12869v1) | 2024-10-18 | 用多个评判者构造偏好有向图，组合后处理循环边。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 去环证据和人类偏好真值独立 |
| [Skill Learning Using Process Mining for Large Language Model Plan Generation](https://arxiv.org/html/2410.12870v1) | 2024-10-18 | 从执行轨迹发现带并行分支的过程模型，以贴合度检索。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 规划库存与线上 execution owner 不同 |
| [In-context KV-Cache Eviction for LLMs via Attention-Gate](https://arxiv.org/html/2410.12876v1) | 2024-10-18 | 用轻量学习门按当前语境决定哪些 token 的 KV 留着。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 当前门由训练决定，与固定工作集共存 |
| [MIND: Math Informed syNthetic Dialogues for Pretraining LLMs](https://arxiv.org/html/2410.12881v1) | 2024-10-18 | 以数学种子构造多轮对话，并分开中间生成与最终答案评测。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 合成数据类型与数学查验条件 |
| [Scaling Laws for Multilingual Language Models](https://arxiv.org/html/2410.12883v1) | 2024-10-18 | 把总训练量、单语份额和语言组合的迁移效应分开估计。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 宏观混语配方依赖具体人口和范式 |
| [MSc-SQL: Multi-Sample Critiquing Small Language Models For Text-To-SQL Translation](https://arxiv.org/html/2410.12916v1) | 2024-10-18 | 从多个低成本 SQL 候选的结构化批评选解。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 受限 text-to-SQL 选择 |
| [Enhancing Mathematical Reasoning in LLMs by Stepwise Correction](https://arxiv.org/html/2410.12934v1) | 2024-10-18 | 用过程监督定位出错步骤后重生成后缀，减少重启整条轨迹。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 一种过程 verifier 消费门 |
| [Merge to Learn: Efficiently Adding Skills to Language Models with Model Merging](https://arxiv.org/html/2410.12937v1) | 2024-10-18 | 新技能训练与基座并行维护，最后以同基座参数增量合并。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 技能合并用量与退化有局部对照 |
| [Facilitating Multi-turn Function Calling for LLMs via Compositional Instruction Tuning](https://arxiv.org/html/2410.12952v1) | 2024-10-18 | 先合成原子/复合任务，再自顶向下生成多步函数调用轨迹。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 合成教材对学习的证据，运行权限未迁移 |
| [MuVi: Video-to-Music Generation with Semantic Alignment and Rhythmic Synchronization](https://arxiv.org/html/2410.12957v1) | 2024-10-18 | 视频语义适配器与按周期训练的音乐同步目标分责。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 音乐生成条件受限操作点 |
| [Evaluating the Instruction-following Abilities of Language Models using Knowledge Tasks](https://arxiv.org/html/2410.12972v1) | 2024-10-18 | 将原知识答案正确和加条件指令正确分别自动评分。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 可验证任务上的说明力 |
| [Flash Inference: Near Linear Time Inference for Long Convolution Sequence Models and Beyond](https://arxiv.org/html/2410.12982v1) | 2024-10-18 | 用增量长卷积块复用频域计算以改善逐 token 确定性生成复杂度。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 特定 LCSM 的算法边界，不泛化到一般注意 |
| [Qtok: A Comprehensive Framework for Evaluating Multilingual Tokenizer Quality in Large Language Models](https://arxiv.org/html/2410.12989v1) | 2024-10-18 | 按 tokenizer 身份去重、用统一词表视野对比语言碎裂。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 固定截面的 tokenizer 诊断 |
| [LLM Chain Ensembles for Scalable and Accurate Data Annotation](https://arxiv.org/html/2410.13006v1) | 2024-10-18 | 对低置信分类以模型串联分级追加标注。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 分类级联标注工作点 |
| [Codellm-Devkit: A Framework for Contextualizing Code LLMs with Program Analysis Insights](https://arxiv.org/html/2410.13007v1) | 2024-10-18 | 用语言无关的程序信息接口封装不同静态分析后端。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 正常开发上下文工具及语言兼容性 |
| [Hypothesis Testing the Circuit Hypothesis in LLMs](https://arxiv.org/html/2410.13032v1) | 2024-10-18 | 分开检验 circuit 的行为等价、独立和最小边集合。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 干预假设检验而非代理电路真值 |
| [Channel-Wise Mixed-Precision Quantization for Large Language Models](https://arxiv.org/html/2410.13056v1) | 2024-10-18 | 同平均位宽下按通道显著性变更重量 bit 并单独保护离群。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限 weight-only 比选 |
| [AERO: Softmax-Only LLMs for Efficient Private Inference](https://arxiv.org/html/2410.13060v1) | 2024-10-18 | 从头训练减少昂贵非线性的隐私推理用语言模型。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 仅参考防御性协议成本边界 |
| [Tuning Language Models by Mixture-of-Depths Ensemble](https://arxiv.org/html/2410.13077v1) | 2024-10-18 | 让后半多层有独立读出，以末层蒸馏并按 token 汇合 logits。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有条件的多深度输出 |
| [Graph-constrained Reasoning: Faithful Reasoning on Knowledge Graphs with Large Language Models](https://arxiv.org/html/2410.13080v1) | 2024-10-18 | 从当前知识图建路径 trie 约束解码局部子串。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 良性知识图问答和有限索引范围 |
| [Communication-Efficient and Tensorized Federated Fine-Tuning of Large Language Models](https://arxiv.org/html/2410.13097v1) | 2024-10-18 | 由张量化低秩更新压通信，保联邦异质数据对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 参数传输量与训练质量的限定折衷 |
| [Controllable Generation via Locally Constrained Resampling](https://arxiv.org/html/2410.13111v1) | 2024-10-18 | 从当前自回归样本编译局部可解分布，再按约束重采样。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 可计算约束需要具体局部假设 |
| [Learning to Summarize from LLM-generated Feedback](https://arxiv.org/html/2410.13116v1) | 2024-10-18 | 把摘要反馈拆为忠实、完整、简洁，再比较偏好信号。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 摘要偏好数据验证 |
| [An Evolved Universal Transformer Memory](https://arxiv.org/html/2410.13166v1) | 2024-10-18 | 用注意历史的特征学习跨头/层的记忆裁剪策略。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保留训练窗和迁移检查；另与逐层固定策略区分 |
| [AdaSwitch: Adaptive Switching between Small and Large Agents for Effective Cloud-Local Collaborative Learning](https://arxiv.org/html/2410.13181v1) | 2024-10-18 | 在同一良性推理解题流程中选择何时从本地模型切到云端。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 路由的实际上下文外发有独立责任 |
| [Router-Tuning: A Simple and Effective Approach for Enabling Dynamic-Depth in Transformers](https://arxiv.org/html/2410.13184v1) | 2024-10-18 | 冻结主干只训练 router，使条件跳过以深层 attention 为主。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 与主干改写/离线删层并列的操作点 |
| [Evaluating Self-Generated Documents for Enhancing Retrieval-Augmented Generation with Large Language Models](https://arxiv.org/html/2410.13192v1) | 2024-10-18 | 对不同类型自产文本和外部检索在同一 RAG 设置做因子对照。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 证据消融随模型、长度、人口变化 |
| [The Geometry of Numerical Reasoning: Language Models Compare Numeric Properties in Linear Subspaces](https://arxiv.org/html/2410.13194v1) | 2024-10-18 | 先从表示读出数值属性，再干预线性子空间核比较变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 数值比较行为诊断 |
| [FaithBench: A Diverse Hallucination Benchmark for Summarization by Modern LLMs](https://arxiv.org/html/2410.13210v1) | 2024-10-18 | 从多模型的总结中对争议样本进行细粒度人标。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 目标摘要范式的检测困难人口 |
| [Estimating the Probabilities of Rare Outputs in Language Models](https://arxiv.org/html/2410.13211v1) | 2024-10-18 | 区分朴素蒙特卡洛、重要性估计与内部尾部分布外推。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 仅统计估计与良性代理验证 |
| [AsymKV: Enabling 1-Bit Quantization of KV Cache with Layer-Wise Asymmetric Quantization Configurations](https://arxiv.org/html/2410.13212v1) | 2024-10-18 | 逐层分别决定 K / V 的 1/2-bit 切换位置。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 层与张量两轴共同调参的具体反例 |
| [Proof Flow: Preliminary Study on Generative Flow Network Language Model Tuning for Formal Reasoning](https://arxiv.org/html/2410.13224v1) | 2024-10-18 | 将形式证明搜索轨迹按生成流模型的回报分布微调。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 形式问题的可验证训练接口 |
| [Quamba: A Post-Training Quantization Recipe for Selective State Space Models](https://arxiv.org/html/2410.13229v1) | 2024-10-18 | 单独裁剪选择性 SSM 输入离群，旋转输出并折叠逆变换。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) · 局部轴、旋转与实际 kernel 分工 |
| [Starbucks: Improved Training for 2D Matryoshka Embeddings](https://arxiv.org/html/2410.13230v1) | 2024-10-18 | 在一个嵌套表示模型中共同训练深度和输出宽度切片。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 单模两轴端点的限定训练样例 |
| [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/html/2410.13232v1) | 2024-10-18 | 让浏览导航候选先预测一步后果再选下一动作。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 良性模拟导航；权限、支付承诺独验 |
| [Atomic Calibration of LLMs in Long-Form Generations](https://arxiv.org/html/2410.13246v1) | 2024-10-18 | 从长回答拆原子事实并分别估置信及验真。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 细分校准可独立回归的测量选择 |
| [A Systematic Investigation of Knowledge Retrieval and Selection for Retrieval Augmented Generation](https://arxiv.org/html/2410.13258v1) | 2024-10-18 | 在同一知识生成任务对检索和选择的人为噪声单独控制。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据选择局部因果条件 |
| [FRAG: Toward Federated Vector Database Management for Collaborative and Secure Retrieval-Augmented Generation](https://arxiv.org/html/2410.13272v1) | 2024-10-18 | 受限的联合加密向量查询原型与近邻搜索预算。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 无通用租户隔离或隐私保证 |
| [SeerAttention: Learning Intrinsic Sparse Attention in Your LLMs](https://arxiv.org/html/2410.13276v1) | 2024-10-18 | 从稠密注意的块级监督学习 top-k 稀疏 prefill 块。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `INFER-PREFILL` [Ch43](../../../../books/part-05-inference-system/43-prefill.md#sparse-prefill少算-attention-之前先要付出-selection-cost) · 发现、选择与稀疏执行已分责；此篇监督与计时的工作点留报告 |
| [Advancing Large Language Model Attribution through Self-Improving](https://arxiv.org/html/2410.13298v1) | 2024-10-18 | 让证据引用先以合成数据热身，再目标化修订与检查。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 局部引用训练数据来源 |
| [Mitigating Hallucinations in Large Vision-Language Models via Summary-Guided Decoding](https://arxiv.org/html/2410.13321v1) | 2024-10-18 | 比较随生成长度的语言偏置，并按摘要重读信号影响解码。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 指定任务上的图像证据读取 |
| [Malleus: Straggler-Resilient Hybrid Parallel Training of Large-scale Models via Malleable Data and Model Parallelization](https://arxiv.org/html/2410.13333v1) | 2024-10-18 | 慢卡发生时联合改变各副本的 TP 宽度、stage 与样本分配。2 + 2 + 3 = 7 | 深入完成 | 整合 `TRAIN-MEGATRON` [Ch40](../../../../books/part-04-training-system/40-megatron.md#distributed-optimizer-与-fsdp-style-state-sharding) · 非一致 TP 布局的状态身份与计划切换 |
| [Probing-RAG: Self-Probing to Guide Language Models in Selective Document Retrieval](https://arxiv.org/html/2410.13339v1) | 2024-10-18 | 用中间隐藏态训练 probe 决定追加检索还是生成。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 检索触发代理与答案验收分别测试 |
| [Limits to scalable evaluation at the frontier: LLM as Judge won't beat twice the data](https://arxiv.org/html/2410.13341v1) | 2024-10-18 | 将有偏 LLM judge 当作可相关的辅助变量估计人类评价。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 有限人标与辅助变量的预算界 |
| [Do LLMs Overcome Shortcut Learning? An Evaluation of Shortcut Challenges in Large Language Models](https://arxiv.org/html/2410.13343v1) | 2024-10-18 | 用受控捷径样本暴露高同分布准确率下的失效。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 限配对压力测试 |
| [Cerberus: Efficient Inference with Adaptive Parallel Decoding and Sequential Knowledge Enhancement](https://arxiv.org/html/2410.13344v1) | 2024-10-18 | 多 token 预测头的内部残差块连线和按熵决定验证模式。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 特定 draft head 的重叠与置信开关 |
| [MagicTailor: Component-Controllable Personalization in Text-to-Image Diffusion Models](https://arxiv.org/html/2410.13370v1) | 2024-10-18 | 将部件显式交给可控个性化的扩散模块。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 在所用扩散资产内的局部部件控制 |
| [Cross-Lingual Auto Evaluation for Assessing Multilingual LLMs](https://arxiv.org/html/2410.13394v1) | 2024-10-18 | 对不同语言使用带人评分的独立 evaluator 比较协议。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 多语评价数据窗口 |
| [BestMan: A Modular Mobile Manipulator Platform for Embodied AI with Unified Simulation-Hardware APIs](https://arxiv.org/html/2410.13407v1) | 2024-10-18 | 常规模拟和实机操作使用相同 API，下沉传感和执行适配。1 + 2 + 2 = 5 | 标准完成 | 仅报告 · 常规实验平台设计 |
| [Shavette: Low Power Neural Network Acceleration via Algorithm-level Error Detection and Undervolting](https://arxiv.org/html/2410.13415v1) | 2024-10-18 | 在欠压网络执行中用算法检测信号检验容许点。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 容错代价需要具体设备和算子复核 |
| [Solving Prior Distribution Mismatch in Diffusion Models via Optimal Transport](https://arxiv.org/html/2410.13431v1) | 2024-10-18 | 由有限时间前向末分布的偏差修订反向初值。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 仅当前先验估计配置 |
| [Parameter-efficient Adaptation of Multilingual Multimodal Models for Low-resource ASR](https://arxiv.org/html/2410.13445v1) | 2024-10-18 | 先以无标注文本适配语音链，再少量语音更新转接。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 小数据 ASR 各阶段界限 |
| [Progressive Mixed-Precision Decoding for Efficient LLM Inference](https://arxiv.org/html/2410.13461v1) | 2024-10-18 | prefill 和 decode 分配精度，decode 预先确定从较高向较低精度切换的阶段。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 存储布局及真实 kernel 边界需要绑定 |
| [IterSelectTune: An Iterative Training Framework for Efficient Instruction-Tuning Data Selection](https://arxiv.org/html/2410.13464v1) | 2024-10-18 | 以聚类保多样，再按当轮轻量质量分选择数据接续训练。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 所用 instruction 人口的局部效率 |
| [State Estimation Transformers for Agile Legged Locomotion](https://arxiv.org/html/2410.13496v1) | 2024-10-18 | 以传感历史显式估计真机不易直接测得的机器人状态。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 良性运动估计接口的限定验证 |
| [Repetition Neurons: How Do Language Models Produce Repetitions?](https://arxiv.org/html/2410.13497v1) | 2024-10-18 | 按重复 onset 前后变化定位和干预连续复读的候选神经元。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 指定配置的文本失效诊断 |
| [RAG-DDR: Optimizing Retrieval-Augmented Generation Using Differentiable Data Rewards](https://arxiv.org/html/2410.13509v1) | 2024-10-18 | 从整条 RAG rollout 评分回传各模块的训练偏好。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 多模块数据反馈仍受相同评价偏差 |
| [PORTAL: Scalable Tabular Foundation Models via Content-Specific Tokenization](https://arxiv.org/html/2410.13516v1) | 2024-10-18 | 在结构不齐表格以内容类型切为统一行编码和不同解码头。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 结构化数据表示的限定工作点 |
| [L3DG: Latent 3D Gaussian Diffusion](https://arxiv.org/html/2410.13530v1) | 2024-10-18 | 先压缩 3D Gaussian 参数形成 latent，再扩散生成室内资产。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 3D 资产生成有限表示 |
| [LLM-based Unit Test Generation via Property Retrieval](https://arxiv.org/html/2410.13542v1) | 2024-10-18 | 为正常软件测试按目标方法性质检索相关既有测试。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 限普通单元测试，查验依实际测试断言 |
| [Integrating Temporal Representations for Dynamic Memory Retrieval and Management in Large Language Models](https://arxiv.org/html/2410.13553v1) | 2024-10-18 | 在对话记忆召回用显式时间状态区分事件顺序和重复关联。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 特定时间/语义权重界限 |
| [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/html/2410.13571v1) | 2024-10-18 | 由驾驶视频世界模型补特定轨迹，再训时空外观表示。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 模拟画面与真实反馈不混 |
| [Preference Aligned Diffusion Planner for Quadrupedal Locomotion Control](https://arxiv.org/html/2410.13586v1) | 2024-10-18 | 先在离线轨迹训练扩散控制候选，再用线上偏好调整。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 良性台架场景内的政策适配 |
| [H2OVL-Mississippi Vision Language Models Technical Report](https://arxiv.org/html/2410.13611v1) | 2024-10-18 | 已有 H2OVL 工件后补两档模型的多尺度 tile、连接器和混训数据对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 小模型 OCR 对照受其数据和架构混杂限制 |
| [Latent Space Chain-of-Embedding Enables Output-free LLM Self-Evaluation](https://arxiv.org/html/2410.13640v1) | 2024-10-18 | 用中间 hidden 的幅度/路径形状诊断回答正确性。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 行为置信代理，与输出验真分开 |
| [SimpleToM: Exposing the Gap between Explicit ToM Inference and Implicit ToM Application in LLMs](https://arxiv.org/html/2410.13648v1) | 2024-10-18 | 用同一故事分问知道什么、会怎么做和判断是否合理。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 受控模型行为诊断 |
| [Diffusion Curriculum: Synthetic-to-Real Generative Curriculum Learning via Image-Guided Diffusion](https://arxiv.org/html/2410.13674v1) | 2024-10-18 | 以图像条件调节合成样本与真图像接近度形成训练课程。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 合成到真实课程有特定人口 |
| [Exploring the Design Space of Visual Context Representation in Video MLLMs](https://arxiv.org/html/2410.13694v1) | 2024-10-18 | 在固定视觉 token 预算内分别分配帧数和帧内特征数。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限定视频 VLM 的预算分配对照 |
| [Unconstrained Model Merging for Enhanced LLM Reasoning](https://arxiv.org/html/2410.13699v1) | 2024-10-18 | 同架构权重合并和异构模型蒸馏分别求解。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 搜索/蒸馏限定的质量预算 |
| [MIRAGE-Bench: Automatic Multilingual Benchmark Arena for Retrieval-Augmented Generation Systems](https://arxiv.org/html/2410.13716v1) | 2024-10-18 | 以多项便宜信号学习代理排序，再与 LLM arena 排名对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 限固定判分继承与独立校验 |
| [Reducing the Transformer Architecture to a Minimum](https://arxiv.org/html/2410.13732v1) | 2024-10-18 | 以逐项移除 MLP 和注意配置核小任务的结构需求。1 + 2 + 2 = 5 | 标准完成 | 仅报告 · 小任务的结构反例 |
| [Improving Multi-modal Large Language Model through Boosting Vision Capabilities](https://arxiv.org/html/2410.13733v1) | 2024-10-18 | 视觉和语言各自使用独立 LoRA；视觉前端融合不同感知信号。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限 VLM 适配互扰对照 |
| [MobA: A Two-Level Agent System for Efficient Mobile Task Automation](https://arxiv.org/html/2410.13757v1) | 2024-10-18 | 普通移动应用任务把上层计划检查与下层 GUI 元素执行分开。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 良性 GUI 测评和可观察执行边界 |
| [Aggregation Artifacts in Subjective Tasks Collapse Large Language Models' Posteriors](https://arxiv.org/html/2410.13776v1) | 2024-10-18 | 比较人群分布与单聚合标签导致的上下文输出差别。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 主观人口、聚合协议和指标需同行保存 |
| [The Mystery of the Pathological Path-star Task for Language Models](https://arxiv.org/html/2410.13779v1) | 2024-10-18 | 固定现成路径星图任务对训练/推断符号顺序做因子对照。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 诊断任务内的模型限制 |
| [Optimal Quantization for Matrix Multiplication](https://arxiv.org/html/2410.13780v1) | 2024-10-18 | 给定每元素码率下以格量化估计矩阵乘积，并分理论与 kernel。2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 数学失真目标与部署开销保持独立 |
| [Looking Inward: Language Models Can Learn About Themselves by Introspection](https://arxiv.org/html/2410.13787v1) | 2024-10-18 | 比较模型预测自身和他者行为，并干预内部状态做有限反事实。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限模型自预测/干预测量 |
| [Modeling Future Conversation Turns to Teach LLMs to Ask Clarifying Questions](https://arxiv.org/html/2410.13788v1) | 2024-10-18 | 把澄清后的未来回答纳入偏好标签，再分获得信息与多问成本。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 模拟对话构造限定 |
| [Learning Graph Quantized Tokenizers for Transformers](https://arxiv.org/html/2410.13798v1) | 2024-10-18 | 将局部图邻域映射离散 code，训练序列消费者。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 图专用表示与 transformer 接口对照 |
| [BenTo: Benchmark Task Reduction with In-Context Transferability](https://arxiv.org/html/2410.13804v1) | 2024-10-18 | 以任务 demonstrations 的跨任务效应选择缩减 benchmark。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · benchmark 压缩可能漏稀有安全/能力尾部 |
| [Guided Reinforcement Learning for Robust Multi-Contact Loco-Manipulation](https://arxiv.org/html/2410.13817v1) | 2024-10-18 | 良性机器人多接触任务中合并单条示范导引与闭环策略训练。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 良性装置的训练对照 |
| [AgentOccam: A Simple Yet Strong Baseline for LLM-Based Web Agents](https://arxiv.org/html/2410.13825v1) | 2024-10-18 | 简化普通网站 action/observation 表达，并保可回溯导航。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 良性网页代理基线 |
| [A Common Pitfall of Margin-based Language Model Alignment: Gradient Entanglement](https://arxiv.org/html/2410.13828v1) | 2024-10-18 | 用 chosen/rejected log-prob 梯度相关解释 margin 上升而两侧可同降。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#chosen-probability-也可能下降) · 两侧梯度与绝对似然分开 |
| [Active-Dormant Attention Heads: Mechanistically Demystifying Extreme-Token Phenomena in LLMs](https://arxiv.org/html/2410.13835v1) | 2024-10-18 | 把 sink 注意、V 范数低与残差尖峰分别干预和统计。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 理论代理与真实 LM 边界 |
| [ORSO: Accelerating Reward Design via Online Reward Selection and Policy Optimization](https://arxiv.org/html/2410.13837v1) | 2024-10-18 | 边训练边选择 shaping reward，以同一外部目标评估候选。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 只用普通模拟奖励设计和任务测量 |
| [Accelerating Codec-based Speech Synthesis with Multi-Token Prediction and Speculative Decoding](https://arxiv.org/html/2410.13839v1) | 2024-10-18 | 首层语义声码的多头预测由候选间转移分数联合修正。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 只采用良性语音合成证据和指定 codec |
| [SimLayerKV: A Simple Framework for Layer-Level KV Cache Reduction](https://arxiv.org/html/2410.13846v1) | 2024-10-18 | 对每请求早期注意分布选择只保首尾 KV 的层。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任) · 区分完整检索责任与局部时间支撑，具体逐层请求策略留报告 |
| [Adaptive Subsampling and Learned Model Improve Spatiotemporal Resolution of Tactile Skin](https://arxiv.org/pdf/2410.13847v1) | 2024-10-18 | 对普通物品触觉选择部分像素采样，以已训练字典恢复接触形状。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 常规触觉原型，限已知传感器/样本、无实时控制认证 |
| [Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2410.13848v1) | 2024-10-18 | 独立视觉理解和视觉生成编码器接同一因果主干，以两个输出头分责。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#混合表示) · 同主干与双表示生产契约 |
| [Influence Functions for Scalable Data Attribution in Diffusion Models](https://arxiv.org/html/2410.13850v1) | 2024-10-18 | 以 K-FAC 近似曲率完成扩散模型训练数据影响估计。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 估计梯度/曲率而非实际数据血缘 |
| [How Numerical Precision Affects Mathematical Reasoning Capabilities of LLMs](https://arxiv.org/html/2410.13857v1) | 2024-10-18 | 用精度与问题长度假设分开界定定深 transformer 的基本算术可解性。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 保固定 depth、编码和算术种类 |
| [\gamma-MoD: Exploring Mixture-of-Depth Adaptation for Multimodal Large Language Models](https://arxiv.org/html/2410.13859v1) | 2024-10-18 | 按注意图秩指派浅/深多模态跳算位置，再训路由配置。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 训练/推理预算和多模态数据限定 |
| [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://arxiv.org/html/2410.13860v1) | 2024-10-18 | 在室内多视角选图定位后将目标 2D 证据映回 3D。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 室内视觉定位的投影前提 |
| [PUMA: Empowering Unified MLLM with Multi-granular Visual Generation](https://arxiv.org/html/2410.13861v1) | 2024-10-18 | 将统一多模态主干的生成条件拆成不同空间粒度。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 多粒度条件消费的任务选点 |
| [Improved Convergence Rate for Diffusion Probabilistic Models](https://arxiv.org/html/2410.13738v1) | 2024-10-18 | 给特定 score 假设下随机中点扩散采样的新收敛分析。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 仅限所列 score 与分布假设 |
| [Probing the Latent Hierarchical Structure of Data via Diffusion Models](https://arxiv.org/html/2410.13770v1) | 2024-10-18 | 沿扩散噪声强度读出数据中相关性的层次变化。2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 区分模拟真值与真实代理 |
| [From Gradient Clipping to Normalization for Heavy Tailed SGD](https://arxiv.org/html/2410.13849v1) | 2024-10-18 | 在重尾梯度噪声的给定矩假设下分析正规化 SGD。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 优化假设和真实工作负载分开 |
| [Improving Instruction-Following in Language Models through Activation Steering](https://arxiv.org/html/2410.12877v1) | 2024-10-18 | 把有无同一输出约束时的残差激活差用作推理控制，分层叠加两个行为向量。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 有限同族模型和可自动验的输出约束，需要实际校准 |
| [aiXcoder-7B: A Lightweight and Effective Large Language Model for Code Completion](https://arxiv.org/html/2410.13187v1) | 2024-10-18 | 代码补全保留 FIM 序列接口，用语法节点和行末约束训练缺口，跨文件样本另按相似度／依赖采样。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 具体训练教材设计，权重发布与本窗论文分开 |
| [LLM-Rank: A Graph Theoretical Approach to Pruning Large Language Models](https://arxiv.org/html/2410.13299v1) | 2024-10-18 | 将解码器 FFN 串接成评分图，结合原网络的校准激活后裁去对应通道。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 裁剪评分原型，运行时仍需实测 |
| [Think Thrice Before You Act: Progressive Thought Refinement in Large Language Models](https://arxiv.org/html/2410.13413v1) | 2024-10-18 | 将观察到的改进过程编进监督目标，以强弱模型筛轨迹，用旧草案条件化最终答案监督，再另计一致性与置信项。2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 受限的自我修订训练和迭代预算比较 |
| [Multilinear Mixture of Experts: Scalable Expert Specialization through Factorization · v4](https://arxiv.org/html/2402.12550v4) | 2024-10-18 | 重要修订：张量因子专家新增参数/计算口径和层级分解对照。不重复评分 | 深入完成 | 仅报告 · 修订增加对照和表示分解限定 |
| [ActiveRAG: Autonomously Knowledge Assimilation and Accommodation through Retrieval-Augmented Agents · v2](https://arxiv.org/html/2402.13547v2) | 2024-10-18 | 重要修订：补不同学习角色对检索材料的吸收、一致性和失败模式。不重复评分 | 深入完成 | 仅报告 · 良性检索 QA 的方法与失败分析 |
| [LLoCO: Learning Long Contexts Offline · v2](https://arxiv.org/html/2404.07979v2) | 2024-10-18 | 重要修订：补压缩 encoder 的消费者绑定、单样本多 adapter 限制和上下文长对照。不重复评分 | 深入完成 | 仅报告 · 本版新增结果和限制使原部署判断更窄 |
| [Scaling Laws and Compute-Optimal Training Beyond Fixed Training Durations · v3](https://arxiv.org/html/2405.18392v3) | 2024-10-18 | 重要修订：加入 1B/8B 分层次比较与选 cooldown 时长的补证。不重复评分 | 深入完成 | 仅报告 · 局部规模边界补足已有 recipe |
| [VideoTree: Adaptive Tree-based Video Representation for LLM Reasoning on Long Videos · v2](https://arxiv.org/html/2405.19209v2) | 2024-10-18 | 重要修订：补 Video-MME 长视频评估、效率拆分与 encoder 组件消融。不重复评分 | 深入完成 | 仅报告 · 新域和调用成本的受限对照 |
| [MagR: Weight Magnitude Reduction for Enhancing Post-Training Quantization · v2](https://arxiv.org/html/2406.00800v2) | 2024-10-18 | 重要修订：增加校准特征近似秩亏和拨给正则的超参数实验。不重复评分 | 深入完成 | 仅报告 · 只新增校准条件和工作量分账 |
| [A Theory for Token-Level Harmonization in Retrieval-Augmented Generation · v2](https://arxiv.org/html/2406.00944v2) | 2024-10-18 | 重要修订：补含 GPT 以外基础的 token 级双路 proxy 及成本比较。不重复评分 | 深入完成 | 仅报告 · 统计 proxy 与实测双路开销 |
| [LightPAL: Lightweight Passage Retrieval for Open Domain Multi-Document Summarization · v2](https://arxiv.org/html/2406.12494v2) | 2024-10-18 | 重要修订：将图构建、初始搜索、补充检索和人判摘要对比分开计。不重复评分 | 深入完成 | 仅报告 · 改进已有图索引的证据口径 |
| [ShadowLLM: Predictor-based Contextual Sparsity for Large Language Models · v2](https://arxiv.org/html/2406.16635v2) | 2024-10-18 | 重要修订：补全局剪枝的不均匀分配和 Llama2/OPT 工作点。不重复评分 | 深入完成 | 仅报告 · 有限模型/任务的全局策略证据 |
| [Mixture of In-Context Experts Enhance LLMs' Long Context Awareness · v2](https://arxiv.org/html/2406.19598v2) | 2024-10-18 | 重要修订：新增从零预训的 49M RoPE 角度路由小实验。不重复评分 | 深入完成 | 仅报告 · 新证据只绑定受限 toy 预训练 |
| [Understanding and Mitigating Language Confusion in LLMs · v2](https://arxiv.org/html/2406.20052v2) | 2024-10-18 | 重要修订：新增 beam 等解码、语言检测口径和额外标注排查。不重复评分 | 深入完成 | 仅报告 · 同族测量条件和反例扩充 |
| [InferAct: Inferring Safe Actions for LLM-Based Agents Through Preemptive Evaluation and Human Feedback · v2](https://arxiv.org/html/2407.11843v2) | 2024-10-18 | 重要修订：加入出手之前的风险复判校准和开销对照。不重复评分 | 深入完成 | 仅报告 · 仅防护性聚合对照 |
| [Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach · v2](https://arxiv.org/html/2407.16833v2) | 2024-10-18 | 重要修订：以去上下文正确样本的对照检查检索/长上下文的内知识混杂。不重复评分 | 深入完成 | 仅报告 · 检索/长上下文的非独立人口对照 |
| [KOI: Accelerating Online Imitation Learning via Hybrid Key-state Guidance · v3](https://arxiv.org/html/2408.02912v3) | 2024-10-18 | 重要修订：补语义/运动关键状态拆解与操作场景验证。不重复评分 | 深入完成 | 仅报告 · 指定良性操作的复现边界 |
| [LinFusion: 1 GPU, 1 Minute, 16K Image · v3](https://arxiv.org/html/2409.02097v3) | 2024-10-18 | 重要修订：补扩散 backbone 全换线性层失败与部分保留的实证。不重复评分 | 深入完成 | 仅报告 · 全替换的反例明确原路线适用域 |
| [Adjoint Matching: Fine-tuning Flow and Diffusion Generative Models with Memoryless Stochastic Optimal Control · v3](https://arxiv.org/html/2409.08861v3) | 2024-10-18 | 重要修订：修正 adjoint matching 的 stationary-point 条件期望论证。不重复评分 | 深入完成 | 仅报告 · 需要对读的数学修证，未复核完整附录证明 |
| [Temporally Consistent Factuality Probing for Large Language Models · v2](https://arxiv.org/html/2409.14065v2) | 2024-10-18 | 重要修订：增加原事实一致性指标在不同模型、输出人口下的限制。不重复评分 | 深入完成 | 仅报告 · 只针对同族新测量边界 |
| [TinyClick: Single-Turn Agent for Empowering GUI Automation · v2](https://arxiv.org/html/2410.11871v2) | 2024-10-18 | 重要修订：补 GUI 单点定位输入比例、失效类型与统计分辨率。不重复评分 | 深入完成 | 仅报告 · 新证据只调窄一般 GUI 工作点 |

## 4. 证据与知识整合

### [Chat Completions 音频预览接口](https://community.openai.com/t/audio-support-in-the-chat-completions-api/983234)

[作者首帖元数据](https://community.openai.com/t/audio-support-in-the-chat-completions-api/983234.json) 为 2024-10-17T18:41:20.444Z，即北京时间 10-18 02:41。首位管理员原帖与 [API changelog](https://developers.openai.com/api/docs/changelog) 指向混合 text/audio 输入，可返回 text/audio 并支持工具调用的预览；[原 Realtime 发布](../03/README.md#4-证据与知识整合) 已覆盖有状态的低时延会话。原更早发布正文只承诺后来供应音频请求；snapshot 名的 10-01 日期不充当可调用时钟。服务接口声明不授内部音频实现、实时延迟或所有工具都能运行。

### [Vertex AI Managed Llama 3.1 405B GA](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_18_2024)

原 Vertex Release Notes 10-18 的一条 GA 公告夹在 10-09 SDK tokenizer 与 10-22 条目之间。没有调度、权重、配额、机型兼容或 SLO 的独立验收数据，关闭为产品交付边界。

### [Meta Lingua 初始公开训练框架](https://github.com/facebookresearch/lingua/commit/575fb6eb378e29b87909516072d36c26e8d3c618)

[公开事件](https://data.gharchive.org/2024-10-18-15.json.gz) 15:31:01Z，与作者当日公告和初始 commit 15:45:22Z 相符但各自只证公开仓和对象。固定 575fb6e 的 `distributed.py` 要求 replica × shard × TP 等于 world size；`checkpoint.py:195–285` 以 distcp 存模型/优化器，并按 DP rank 保存 train_state，`data.py` 分读入/取样/打包及预取状态。代码证这几个分责，不承诺原版本对任意布局变化精确恢复、生产吞吐或下游通用性。公开日不由内部 authored 时间推。

### [Spirit LM Expressive 首发工件](https://github.com/facebookresearch/spiritlm/blob/main/MODEL_CARD.md)

固定[旧论文 v1](https://arxiv.org/html/2402.05755v1) §§3–5 的词边界语音与文字交错是旧技术。作者卡的 Architecture/Release Date 明示 10-18 发布，Expressive 工件改用 Wav2vec2 加线性投影抽取 style，论文的 Speechprop 与工件分开；Base 只有音素，Expressive 额外有 pitch/style。15:58:40Z 有公开仓活动。模型卡列非商用研究权属，外部检查点拒绝访问即停，未验证波形质量或运行。v2 提交 19:18:41Z 已在本窗外，不借 v2 推回。

### [LayerSkip 合入 Llama 3.2 1B 兼容改动](https://github.com/facebookresearch/LayerSkip/pull/8)

PR 原实体 createdTime 10-17T21:07:01Z、mergedTime 21:25:39Z，同落北京时间 10-18；10-20 是后续交叉引用。[实际合入差分 2f8a4ed](https://github.com/facebookresearch/LayerSkip/commit/2f8a4edad45ab5856b8148a00d229bfd864a45f2) 只改变 requirements 和 llama_model_utils.py，Transformers 4.34.1→4.45.2，以本地 causal mask/helper 和 legacy KV ↔ DynamicCache 适配浅层和核验路径。六中间 patch 内稍后的清理在 squash 中已经归并，不把临时无效尝试当上线。无实际延迟/正确性复现，指定权重 401 保留。原榜 R726 [v2](https://arxiv.org/html/2404.16710v2) 与 [v3](https://arxiv.org/html/2404.16710v3) 规范化正文均为 1024 行且相同。

### [MovieGenBench 音频提示工件](https://github.com/facebookresearch/MovieGenBench/commit/005d3d6ee2bc460e548c426fe697aef7465ea003)

[技术报告 §6.3.2](https://ai.meta.com/static-resource/movie-gen-research-paper) 的 527 段评测设定已在此前 Movie Gen 家族中。本次取 [GitHub 主线公开事件](https://data.gharchive.org/2024-10-18-14.json.gz) 10-18T14:31:34Z（BJT 22:31:34）及其[固定树](https://github.com/facebookresearch/MovieGenBench/tree/005d3d6ee2bc460e548c426fe697aef7465ea003/benchmark)，确认两份 JSONL 均可实际读取。根对象 760bfa3 的 authored/committer 早些，但本条用具时公开事件和前后树绑定，只称该阶段已公开的工件。两文件各 527 个唯一 ID，ID 集完全相同，每个 ID 的 `video_prompt` 完全一致，`audio_prompt` 则 0/527 相同，联合版另有 `music_prompt`。数据支持按相同视频条件检查两种任务，不能当 1,054 个独立视频场景，不能隔离只加配乐的模型效果。本次未验证媒体归档、标签质量或生成能力，在报告中记录输入工件，不改 Books。

### [Disaggregating Embedding Recommendation Systems with FlexEMR](https://arxiv.org/html/2410.12794v1)

原榜 [N2](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item2)。§2.3–3 将 ranker 热访问缓存、分片处池化与多线程 RDMA lookup 分责。§4 / Figs.7–8 是缓存和 RDMA 两个局部原型，对取同样 embedding 的朴素跨机路径有效，未测完整池化的成本和在线推荐端到端尾部。

### [Optimizing and Evaluating Enterprise Retrieval-Augmented Generation (RAG): A Content Design Perspective](https://arxiv.org/html/2410.12812v1)

原榜 [N16](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item16)。§§3–5 记录独立 search API、结构化主题及人工线上回读，按问题、返回证据、答案拆问题并反哺文档。图中使用比例和反馈率是单站产品文档，不能隔离一次改文档的因果收益。

### [ChatVTG: Video Temporal Grounding via Chat with Video Dialogue Large Language Models](https://arxiv.org/html/2410.12813v1)

原榜 [N17](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item17)。§3.3 / Fig.2 先滑窗多提示生成文字、再匹配和细化。§4 的 Charades-STA、ActivityNet-Captions、TACoS 分开，五个细窗是 Charades 配置，错 caption 会误导搜索且还要支付每窗模型调用。

### [AVID: Adapting Video Diffusion Models to World Models](https://arxiv.org/html/2410.12822v1)

原榜 [N22](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item22)。10-01 Submission 不是本日报的公告日期。§3.3 / Fig.1 的 3D UNet 读中间去噪估计，学习何处保留预训练预测、何处施加动作分支。§4 / Tables 1–3 对 CoinRun 或 RT1 同视频/动作配对，消融不授任意闭源视频 API 能读取中间步骤，也无现实控制闭环验证。

### [RecurFormer: Not All Transformer Heads Need Self-Attention](https://arxiv.org/html/2410.12850v1)

原榜 [N39](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item39)。§3.1–3.2 先识别 recency 头再换 Mamba，剩余 attention 头保长程 KV。§4/Tables 2–4 分别测回忆代理、perplexity 和容量，MQAR 要保部分 attention，不能按全原模型外推回忆或无需改权重。

### [VibeCheck: Discover and Quantify Qualitative Differences in Large Language Models](https://arxiv.org/html/2410.12851v1)

原榜 [N40](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item40)。§§4–5/App.D 分开发现者与复判者、有调换两份回答顺序的复核；对四类读取的非事实属性不代表全域正确性，真实会话偏好也受话题人口和标签关联影响。

### [TPO: Aligning Large Language Models with Multi-branch & Multi-step Preference Trees](https://arxiv.org/html/2410.12854v1)

原榜 [N43](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item43)。§§3.1–3.2 / Fig.1 把分支排序和步级 reward 分责。§4/Tables 1–3 固定作者的样本树比较 DPO 和模块删减，分数学同分布和代码迁移；排序与生成反馈可信度需要独立验证。

### [Enhancing Long Context Performance in LLMs Through Inner Loop Query Mechanism](https://arxiv.org/html/2410.12859v1)

原榜 [N48](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item48)。§3 与 App.A 区分层级索引建造、问题/中间提示、证据回流；§4 长文任务的命中和答案成绩依赖原树摘要、top-k 和回取预算，未证明类别外可减少上下文。

### [Language Model Preference Evaluation with Multiple Weak Evaluators](https://arxiv.org/html/2410.12869v1)

原榜 [N57](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item57)。§2 分模型投票与去环，§§4–6 将回答选择、模型排序和指令训练分别测量。图一致性改善不能识别共享评判偏差，除边也会损失少数观点。

### [Skill Learning Using Process Mining for Large Language Model Plan Generation](https://arxiv.org/html/2410.12870v1)

原榜 [N58](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item58)。§§3–5 区分过程发现、模型保存和 conformance 检索，验证是特定规划任务中的生成效果。日志错漏、分支支持及产权审批仍要在运行时核，流程匹配不授权执行。

### [In-context KV-Cache Eviction for LLMs via Attention-Gate](https://arxiv.org/html/2410.12876v1)

原榜 [N61](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item61)。§3.3–3.4/Fig.2 在 MHA 前按每头各 token 的表示作留存门，同 token 自读保留；§4 把冻主干仅训 gate 的 CPT 和 SFT 分开，按指定模型与任务测试驱逐率、质量。门训练会消耗预算，不能由选中证明未来 query 相关性。

### [MIND: Math Informed syNthetic Dialogues for Pretraining LLMs](https://arxiv.org/html/2410.12881v1)

原榜 [N66](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item66)。§方法和训练对照按数学预训练任务报告，不把合成数量作为独立的推理强度，也不能替代同基座同总 tokens 的数据混合预算对比。

### [Scaling Laws for Multilingual Language Models](https://arxiv.org/html/2410.12883v1)

原榜 [N68](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item68)。§方法/多语尺度拟合分别读并结合不同语言对实验；高低资源语言不是单一混合百分比可互换，拟合模型和语种场景限定外推，算力、tokenizer 与训练人口须配齐。

### [MSc-SQL: Multi-Sample Critiquing Small Language Models For Text-To-SQL Translation](https://arxiv.org/html/2410.12916v1)

原榜 [N79](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item79)。§方法与 Spider/BIRD 等实验区分生成及比较，验证依赖作者交付的查询候选、有限数据库测试和额外模型读取次数，运行时执行授权/写入边界独立。

### [Enhancing Mathematical Reasoning in LLMs by Stepwise Correction](https://arxiv.org/html/2410.12934v1)

原榜 [N85](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item85)。§3.3–3.4 的 verifier 与 revise 独立，§4 按数学题和调用配置比较 best-of-N；前半段误归因会固定错误，token 对照不涵盖评分器训练或不同延迟栈。

### [Merge to Learn: Efficiently Adding Skills to Language Models with Model Merging](https://arxiv.org/html/2410.12937v1)

原榜 [N86](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item86)。§§2–4 相比 continual fine-tuning 和数据混合重训，科学阅读与普通代码任务分开看。收益依赖可共享参数坐标和配方，一次成功合并不能签全部旧能力或未知技能无干扰。

### [Facilitating Multi-turn Function Calling for LLMs via Compositional Instruction Tuning](https://arxiv.org/html/2410.12952v1)

原榜 [N94](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item94)。§2.3 / App.A–C 底层函数规格与上层任务分解供训练，§3 比较数据替换/混合与模拟调用分数。轨迹一致性不代真实 API schema、服务权限或成本。

### [MuVi: Video-to-Music Generation with Semantic Alignment and Rhythmic Synchronization](https://arxiv.org/html/2410.12957v1)

原榜 [N99](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item99)。§3–4 视觉语义和节奏对齐有分开消融，用 flow 音乐 latent 消费条件。作者样本与对齐分数不等实际混音质量、跨版权人群或视频剪辑的实时保持。

### [Evaluating the Instruction-following Abilities of Language Models using Knowledge Tasks](https://arxiv.org/html/2410.12972v1)

原榜 [N106](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item106)。§3.1–3.5 的条件修改、选项关系和干扰指令能区分知识损失与遵循失败。§4 按给定公开模型和精确匹配评分，合规格式不保证开放任务目标完成。

### [Flash Inference: Near Linear Time Inference for Long Convolution Sequence Models and Beyond](https://arxiv.org/html/2410.12982v1)

原榜 [N110](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item110)。§3 以块递归调度已产生序列和待更新的卷积范围，区分 exact 数学卷积与数值误差。§4 框架依赖可响应的结构属性与 block 复杂度，§5 Hyena 对照有限，保 FFT 缓冲、cache 和实现费用，不把近线性理论当任意模型级 wall time。

### [Qtok: A Comprehensive Framework for Evaluating Multilingual Tokenizer Quality in Large Language Models](https://arxiv.org/html/2410.12989v1)

原榜 [N115](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item115)。§2.1–2.3 将 58 个 Arena 模型归并为 13 个 tokenizer，按语言标注/词表粒度观测质量，文本样本、文字体系与覆盖协议支配部署开销，词表重叠不担保语言能力。

### [LLM Chain Ensembles for Scalable and Accurate Data Annotation](https://arxiv.org/html/2410.13006v1)

原榜 [N125](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item125)。§III–V 用置信条件决定把样本交给下级，对照单分类器和阈值/成本。阈值依人口校准，重放模型仍消耗调用，长尾标签要独立人判。

### [Codellm-Devkit: A Framework for Contextualizing Code LLMs with Program Analysis Insights](https://arxiv.org/html/2410.13007v1)

原榜 [N126](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item126)。§V–VII 的语法、调用关系及程序分析 payload 供普通助手检索或生成，Java/Python 覆盖和案例不是任意项目的完整调用图或动态边证明。

### [Hypothesis Testing the Circuit Hypothesis in LLMs](https://arxiv.org/html/2410.13032v1)

原榜 [N144](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item144)。§§3–4 用补集、同规模随机 circuit 和逐边干预构造反例，人工编译小任务与自然模型结果分开。消融设定和输入人口改变结论，不能把单回归最小性当唯一电路。

### [Channel-Wise Mixed-Precision Quantization for Large Language Models](https://arxiv.org/html/2410.13056v1)

原榜 [N155](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item155)。§3.2 分非均匀量化和 outlier 保护，§4 Tables2–4 的 C4/WikiText-2、OPT/LLaMA2 对照显示部分 SqueezeLLM 质量更好但量化工作内存不同。分别核校准峰值、打包实际字节与合适 kernel，分数不能给线上速度。

### [AERO: Softmax-Only LLMs for Efficient Private Inference](https://arxiv.org/html/2410.13060v1)

原榜 [N158](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item158)。§3–4 将 LayerNorm/FFN 非线性撤除后的不稳定与 softmax 熵正则、缩减计算分开。§5 的 GPT-2/CodeParrot 和指定协议成本只证作者设置，不推任意模型的安全级别、威胁模型或精度。

### [Tuning Language Models by Mixture-of-Depths Ensemble](https://arxiv.org/html/2410.13077v1)

原榜 [N165](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item165)。§2.1–2.3 与 §4 将共享主干、晚层读出和 Top-K 早出分开。LLaMA 全/LoRA 对照有限且主动清理了训练数据泄漏样本，跨任务质量与速度不能相互背书。

### [Graph-constrained Reasoning: Faithful Reasoning on Knowledge Graphs with Large Language Models](https://arxiv.org/html/2410.13080v1)

原榜 [N167](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item167)。§4.2–4.4 和 §5 WebQSP/CWQ 验已生成路径可查、问答分数及成本；受实体匹配、图覆盖、跳数和分支范围决定，路径可走不等答案有足够语义支持。

### [Communication-Efficient and Tensorized Federated Fine-Tuning of Large Language Models](https://arxiv.org/html/2410.13097v1)

原榜 [N179](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item179)。§方法用因子替代完整局部适配量并定义客户端与中心聚合，原实验模型/数据切分的参数量及任务分数不能认证隐私、不通信或任意秩下等效。

### [Controllable Generation via Locally Constrained Resampling](https://arxiv.org/html/2410.13111v1)

原榜 [N186](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item186)。§3 区分原 AR 联合分布与局部替代品，§4 在简单序列、受控生成任务衡量满足率和质量。局部近似可能遗漏跨位依赖，所给约束概率不是原模型的全局条件分布。

### [Learning to Summarize from LLM-generated Feedback](https://arxiv.org/html/2410.13116v1)

原榜 [N188](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item188)。FeedSum 的 §方法/结果先分多个评分维度，再训练或比较组合。模型反馈和人类评价角色分开，摘要长度和域会影响三项权衡，不从标签数认证审阅质量。

### [An Evolved Universal Transformer Memory](https://arxiv.org/html/2410.13166v1)

原榜 [N212](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item212)。§3 的小网络消费 attention 的时间特征，§4 与 Table 1 的进化优化应用于固定主干，有限域/跨模态迁移单列。仍付观测与搜索预算，丢掉的历史不能由保留率恢复。

### [AdaSwitch: Adaptive Switching between Small and Large Agents for Effective Cloud-Local Collaborative Learning](https://arxiv.org/html/2410.13181v1)

原榜 [N217](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item217)。§方法和实验围绕中间步选择、远端调用数和整任务成功；比较依所用小/大模型及预算，不能由合成路由表现承诺真实数据驻留与外发授权。

### [Router-Tuning: A Simple and Effective Approach for Enabling Dynamic-Depth in Transformers](https://arxiv.org/html/2410.13184v1)

原榜 [N218](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item218)。§2/Fig.1 与 §3/Table1 把跳整个 block、MLP 与 Attention 分开，实验为单 RTX A6000 Ada 上规定批量；路由边界不允许任意跳层，也不等适配开销为零。

### [Evaluating Self-Generated Documents for Enhancing Retrieval-Augmented Generation with Large Language Models](https://arxiv.org/html/2410.13192v1)

原榜 [N223](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item223)。§§3–5 的分类包括不同 prose/内容角色，按四个任务至多前 500 个样本观察数量和生成源的条件效应。可读的自产文本不等来自外界的新证据，不用其补缺引文。

### [The Geometry of Numerical Reasoning: Language Models Compare Numeric Properties in Linear Subspaces](https://arxiv.org/html/2410.13194v1)

原榜 [N225](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item225)。§§2–5 的三个属性用 PLS 读出并做 activation 修改。词项、问题格式和模型均固定，干预支持有限内部因果作用，不证同一坐标安放所有算术或所有数值知识。

### [FaithBench: A Diverse Hallucination Benchmark for Summarization by Modern LLMs](https://arxiv.org/html/2410.13210v1)

原榜 [N232](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item232)。§2.3–2.4 的分组采样和标注、§3 的人工一致/检测器比较分开。选难例后各模型错误率不具总体发生率，worst pooling 不等单错误类型粒度。

### [Estimating the Probabilities of Rare Outputs in Language Models](https://arxiv.org/html/2410.13211v1)

原榜 [N233](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item233)。§§2–4 对事先定义属性，在有限小模型/输入分布上以可负担的高样本参考作误差核验。分布变动、输出规则和尾部假设都会改变方差，不能将估计样本数换成人群风险保证。

### [AsymKV: Enabling 1-Bit Quantization of KV Cache with Layer-Wise Asymmetric Quantization Configurations](https://arxiv.org/html/2410.13212v1)

原榜 [N234](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item234)。§§3–5/Fig.3 以 KIVI 的 K 通道、V token 分组为底，分别用 l_K/l_V 配早层更高位。短/长上下文的 Llama-2 7B/13B 质量波动及 KV 字节分开读，未实证所有层可抢到相同 latency 或 K 总比 V 敏感。

### [Proof Flow: Preliminary Study on Generative Flow Network Language Model Tuning for Formal Reasoning](https://arxiv.org/html/2410.13224v1)

原榜 [N242](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item242)。§方法和 Lean 证明实验区分目标的多样性与原证明器/搜索预算，受 proof 检验、样本构成和固定任务限制。不把形式验收迁移到自然语言论证。

### [Quamba: A Post-Training Quantization Recipe for Selective State Space Models](https://arxiv.org/html/2410.13229v1)

原榜 [N246](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item246)。§4.1 的误差界只适用于所设离散 LTI SSM。§4.2–4.3 在选择性 Mamba 输入按校准尾部限幅，输出先 Hadamard、投影吸收逆变换，RMSNorm 和残差留半精度。§5 Mamba/Jamba 质量结果和 A5000/Orin Nano 计时分账，正交恒等式也不证明量化无误差。

### [Starbucks: Improved Training for 2D Matryoshka Embeddings](https://arxiv.org/html/2410.13230v1)

原榜 [N247](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item247)。§3/Fig.2 和 MS MARCO 对照用受限的层数/embedding size 列表验证兼容。低维相似度不是无损，独立小模型和实际索引版本仍需同预算比较。

### [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/html/2410.13232v1)

原榜 [N248](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item248)。§方法/结果分离文本化后状态预测、候选排名与真实执行，WebArena/VisualWebArena 的良性任务观察不等浏览器操作正确或承诺责任，预测错误要回真实环境观察。

### [Atomic Calibration of LLMs in Long-Form Generations](https://arxiv.org/html/2410.13246v1)

原榜 [N253](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item253)。§§2–4 区分事实切分、生成/判别置信、融合与对验证标签评分，后段长回复实验依各事实 checker 与采样人口。原子校准不保证整段联合正确，切分错误会改分母。

### [A Systematic Investigation of Knowledge Retrieval and Selection for Retrieval Augmented Generation](https://arxiv.org/html/2410.13258v1)

原榜 [N260](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item260)。§§3–5/Fig.1 的模拟使命中率、干扰和选后答案分别可观测，作者 WoW 等对话型口径有限。预置 gold passages 不证明真实检索分布，正确检索也不要求所有文本都被使用。

### [FRAG: Toward Federated Vector Database Management for Collaborative and Secure Retrieval-Augmented Generation](https://arxiv.org/html/2410.13272v1)

原榜 [N269](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item269)。§3 的威胁模型和 §方案/实验把索引持有方、查询方及通信、召回分开。要按同参数、攻击面和真实向量尺寸使用具体测量，仅记录防御性结构与配置边界。

### [SeerAttention: Learning Intrinsic Sparse Attention in Your LLMs](https://arxiv.org/html/2410.13276v1)

原榜 [N271](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item271)。§3–4 将 Q/K 池化预测与稀疏 FlashAttention 执行分开，块级标签由改造 kernel 产生，高注意块覆盖仅是代理。§5 分只训 gate 的后训练和 YaRN 与主干联合微调，单 A100 算子/端到端分开，延长到 128k 时几种稀疏 kernel 差距缩小。

### [Advancing Large Language Model Attribution through Self-Improving](https://arxiv.org/html/2410.13298v1)

原榜 [N285](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item285)。§3.1/Figs.1–2 的自产回答、检索和改写新引用各有来源，§实验的引用完整性、精度和任务质量不能充当事实完全证明。检索错漏与自评共偏仍需外部核。

### [Mitigating Hallucinations in Large Vision-Language Models via Summary-Guided Decoding](https://arxiv.org/html/2410.13321v1)

原榜 [N296](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item296)。§§2–5 依据 POS 下的预测差异、摘要输入和受限幻觉对照，区分语言先验代理与对象真值。摘要再编码有额外成本，不能把短序列 hallucination 变化写成全视觉事实验证。

### [Malleus: Straggler-Resilient Hybrid Parallel Training of Large-scale Models via Malleable Data and Model Parallelization](https://arxiv.org/html/2410.13333v1)

原榜 [N304](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item304)。§4 两层求解按设备画像组织 TP/PP，再分层数与每条流水的 micro-batch，保 DP degree 和全局 batch；§5/Fig.6 按最大 TP 宽度逻辑定片、较窄 TP rank 持多片并按序同步；可与旧布局重叠规划，迁移需付费，若状态失联回最近 checkpoint。§7/Fig.7/T2 在 32/64 张 A800 实机上以额外 GPU 进程制造受控慢侧，分别测 32B、70B、110B、4k、全局 batch 默认 64。无慢卡的 70B/110B 上原 DeepSpeed 有更短时间。1024 卡只模拟规划。

### [Probing-RAG: Self-Probing to Guide Language Models in Selective Document Retrieval](https://arxiv.org/html/2410.13339v1)

原榜 [N308](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item308)。§3 使用中间层表示而非只用 query 复杂度预测检索需求，§4 有多种取回基线和多跳任务，probe 既不证明内部已知事实也不保证每次停止有足够证据。

### [Limits to scalable evaluation at the frontier: LLM as Judge won't beat twice the data](https://arxiv.org/html/2410.13341v1)

原榜 [N309](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item309)。§§2–4 把高协议一致率与相邻候选差值分开，Theorem 5 节省界依其给定估计设定和相关系数，MMLU 半合成、HELM 观察及人标人口要分开。不能将论文题名的倍率当成任意标注设计的普适上限。

### [Do LLMs Overcome Shortcut Learning? An Evaluation of Shortcut Challenges in Large Language Models](https://arxiv.org/html/2410.13343v1)

原榜 [N310](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item310)。§4 six shortcuts 与不同 prompting 策略配对，§5 人口之外不证明模型内部只依赖此模式；shortcut 正/反例采样和提示模板都可影响错误差。

### [Cerberus: Efficient Inference with Adaptive Parallel Decoding and Sequential Knowledge Enhancement](https://arxiv.org/html/2410.13344v1)

原榜 [N311](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item311)。§§3–4/Fig.4/Alg.1 内节点依赖使起步重叠而非完全并发，高熵跳过并行猜测，低熵走树核验。§5/MT-Bench 等基线表限定样本及生成结果，阈值与采用的核验规则不提供一般 exact sampling。

### [MagicTailor: Component-Controllable Personalization in Text-to-Image Diffusion Models](https://arxiv.org/html/2410.13370v1)

原榜 [N319](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item319)。§方法按部件采样/分配并做条件训练，实验图像/指标按概念和替换类别；参考图像、遮挡和输出质量不独证物理可组合性或版权。

### [Cross-Lingual Auto Evaluation for Assessing Multilingual LLMs](https://arxiv.org/html/2410.13394v1)

原榜 [N331](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item331)。§方法及结果将 Recon 人标和 Hercule evaluator 的训练/测试拆开，比较语言和评判任务时不混同质量、人标一致、英语迁移。

### [BestMan: A Modular Mobile Manipulator Platform for Embodied AI with Unified Simulation-Hardware APIs](https://arxiv.org/html/2410.13407v1)

原榜 [N338](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item338)。§§2–3/Fig.1 区分多个机器人模块及 PyBullet/实物控制接口。演示证明组件用法，不证明任意机器人可替换、sim/real 状态等价、安全认证。

### [Shavette: Low Power Neural Network Acceleration via Algorithm-level Error Detection and Undervolting](https://arxiv.org/html/2410.13415v1)

原榜 [N343](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item343)。§III–V/Fig.2 的 ABFT 开关与电压、频率和 VGG-16 比较分别记录；检测不等任意 silent corruption 都可发现，触发界和功耗只证所测板/模型。

### [Solving Prior Distribution Mismatch in Diffusion Models via Optimal Transport](https://arxiv.org/html/2410.13431v1)

原榜 [N351](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item351)。§方法与 Figs.1–3 的 OT 估计只支持离散经验初分布下的近似构造，CIFAR-10/CelebA 的图像/时长对照不等分布普适匹配或净采样节省。

### [Parameter-efficient Adaptation of Multilingual Multimodal Models for Low-resource ASR](https://arxiv.org/html/2410.13445v1)

原榜 [N356](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item356)。§方法/实验的 SeamlessM4T 附近配置及低资源语言对照，解耦文字和声音适配阶段；有文本不等方言语音覆盖，比较需声学数据同条件。

### [Progressive Mixed-Precision Decoding for Efficient LLM Inference](https://arxiv.org/html/2410.13461v1)

原榜 [N366](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item366)。§3–4/Figs.1/4 在离线决定固定计划或从预填充状态为本提示一次生成降精度计划，嵌套量化的权重布局使多精度可读取，未逐 token 在线重判。§5 分 RTX 4090/A40 layer CUDA 时间与 FlightLLM NPU 分析模型，保高精度回退并结算读取、校准和预算。

### [IterSelectTune: An Iterative Training Framework for Efficient Instruction-Tuning Data Selection](https://arxiv.org/html/2410.13464v1)

原榜 [N368](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item368)。§2–3/Fig.1 把 diverse subset、质量分、分类器和模型迭代分开，特定比例下的样本节省不代表不同 base/领域同收益；每轮评分、筛选、训模均付费。

### [State Estimation Transformers for Agile Legged Locomotion](https://arxiv.org/html/2410.13496v1)

原榜 [N383](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item383)。§III–IV/Figs.1–2 比序列估计和原 MLP，固定软件、复位及本体的跳跃实验与仿真不能相互推成实际控制安全。

### [Repetition Neurons: How Do Language Models Produce Repetitions?](https://arxiv.org/html/2410.13497v1)

原榜 [N384](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item384)。§方法和结果分别核激活相关、修改后的重复和其他文本能力。定义依文本采样、重复阈值和模型，观测到一组重要神经元仍不能宣布复读唯一原因。

### [RAG-DDR: Optimizing Retrieval-Augmented Generation Using Differentiable Data Rewards](https://arxiv.org/html/2410.13509v1)

原榜 [N392](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item392)。§3.1/Fig.1 给生成和其余模块交替构造带偏好样本；所谓 differentiable data rewards 并非真实生产系统的检索全链自动微分。§实验依评分器、取回人口与 rollout 预算。

### [PORTAL: Scalable Tabular Foundation Models via Content-Specific Tokenization](https://arxiv.org/html/2410.13516v1)

原榜 [N396](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item396)。§3.1–3.4/Fig.1 区分日期/数字/类别等编码，按行做 masked 预测，§4 的预训练和下游性能不证任意 schema 可兼容或跨行关系保留。

### [L3DG: Latent 3D Gaussian Diffusion](https://arxiv.org/html/2410.13530v1)

原榜 [N404](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item404)。§方法区分量化体素 latent 与渲染参数解码，作者室内形状/房间结果保其分辨率、训练分布及解码成本，渲染速度不证明可用几何或泛化。

### [LLM-based Unit Test Generation via Property Retrieval](https://arxiv.org/html/2410.13542v1)

原榜 [N409](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item409)。§方法按类/项目上下文取 example，再核能否编译及覆盖等。复用相近测试可能继承断言错误，覆盖率非功能正确性或安全漏洞鉴定。

### [Integrating Temporal Representations for Dynamic Memory Retrieval and Management in Large Language Models](https://arxiv.org/html/2410.13553v1)

原榜 [N412](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item412)。§方法/Figs.1–2 把事件向量、触发/衰减和回读证据分开，时间近不保证语义相关。原会话切片和推荐实验不能替数据授权、删除和记忆失效回归。

### [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/html/2410.13571v1)

原榜 [N421](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item421)。§方法/Fig.2 分合成轨迹和重建/渲染，§实验的真实/合成及外插视角分开读。合成可帮助给定新路线视角，但不保证合成几何真值、实路行为或闭环安全。

### [Preference Aligned Diffusion Planner for Quadrupedal Locomotion Control](https://arxiv.org/html/2410.13586v1)

原榜 [N430](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item430)。§方法和实验分正常四足步态的离线覆盖与在线对比。偏好监督不能补足所有 OOD 状态，控制器、复位和实机负载须另验。

### [H2OVL-Mississippi Vision Language Models Technical Report](https://arxiv.org/html/2410.13611v1)

原榜 [N442](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item442)。§§4–6/Figs.1–2 明确 0.8B/2B 的 backbone 与 vision token 取舍、两阶段数据及 OCR/通用视觉分项，数据量和 base 同时改变，不能把榜单当 tile 独立增益或手机净时延。早于本窗的产品发布只作身份关系，本窗取 arXiv 原榜完整方法证据。

### [Latent Space Chain-of-Embedding Enables Output-free LLM Self-Evaluation](https://arxiv.org/html/2410.13640v1)

原榜 [N456](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item456)。§§2–4 的 Chain-of-Embedding 是标签限定的潜在特征统计，输出不供判别器不等不执行生成，依模型开放激活、训练/测试划分与人群。

### [SimpleToM: Exposing the Gap between Explicit ToM Inference and Implicit ToM Application in LLMs](https://arxiv.org/html/2410.13648v1)

原榜 [N461](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item461)。§方法及 §结果将显式角色知识预测和隐式行为/评价题分账；可读有限文本的人标及对照可暴露某类失败，非真实行动授权或人的理论心智证明。

### [Diffusion Curriculum: Synthetic-to-Real Generative Curriculum Learning via Image-Guided Diffusion](https://arxiv.org/html/2410.13674v1)

原榜 [N472](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item472)。§方法及结果对靠近程度与顺序做有限数据集质量回归，合成量、真实样本、生成算力需合计；随图而变的分布间距不保证下游鲁棒。

### [Exploring the Design Space of Visual Context Representation in Video MLLMs](https://arxiv.org/html/2410.13694v1)

原榜 [N478](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item478)。§§2–4/Fig.1 的帧层和 embedding 层操作可分开，评测动作/语义和文本视觉不一定取同一点。视频域、训练和原样本分布决定是否选择更高时域或空间密度。

### [Unconstrained Model Merging for Enhanced LLM Reasoning](https://arxiv.org/html/2410.13699v1)

原榜 [N480](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item480)。§3.2–3.3/Fig.1 对同形参数增量搜索、异形专家概率知识融合分责，§实验的数学/常规程序评测和选择预算需同时读取。合并验证不签所有历史技能或所有尺寸。

### [MIRAGE-Bench: Automatic Multilingual Benchmark Arena for Retrieval-Augmented Generation Systems](https://arxiv.org/html/2410.13716v1)

原榜 [N487](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item487)。§方法/Figs.1–2 的多语 RAG 固定检索集合、LLM 配对判分与排序模型分开。低代理成本不能赋予人类 ground truth，语言、检索 population 和参赛生成器会迁移。

### [Reducing the Transformer Architecture to a Minimum](https://arxiv.org/html/2410.13732v1)

原榜 [N493](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item493)。§§2–6/Table 1 比 MNIST/CIFAR-10 的 toy 结构。一种简化仍可训不证明最小通用 transformer，层行为、数值和窄任务证据不能外推 LLM scaling。

### [Improving Multi-modal Large Language Model through Boosting Vision Capabilities](https://arxiv.org/html/2410.13733v1)

原榜 [N494](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item494)。§3/Fig.2 与视觉评测分别读两路 LoRA 和 visual aggregation 部件，参数较少仍改变训练数据与任务处理，不能把聚合视觉分数用作每一模态无干扰。

### [MobA: A Two-Level Agent System for Efficient Mobile Task Automation](https://arxiv.org/html/2410.13757v1)

原榜 [N504](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item504)。§3/Fig.1 将计划、动作有效性、屏幕变更和必要澄清拆开。模拟点击/导航成功不认证后台权限、真实交易或跨系统控件稳定性。

### [Aggregation Artifacts in Subjective Tasks Collapse Large Language Models' Posteriors](https://arxiv.org/html/2410.13776v1)

原榜 [N514](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item514)。§§3–5/Figs.1–2 对情绪等主观任务将 crowd labels 和多数标签单列，推断的 posterior 依模型接口与同类采样，不能由均值拟合证人群意见无偏。

### [The Mystery of the Pathological Path-star Task for Language Models](https://arxiv.org/html/2410.13779v1)

原榜 [N516](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item516)。§§1–3/Fig.1 区分 teacher forcing、图路径结构和顺序捷径；原有限图族不等一般规划。短任务有失效分支，保持题目生成和输入格式。

### [Optimal Quantization for Matrix Multiplication](https://arxiv.org/html/2410.13780v1)

原榜 [N517](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item517)。§§III–VI 区分随机矩阵上的下界、通用构造的假设和有限实际实现。乘积误差及压缩码率不自动担保端到端模型质量、可用 kernel 或不同精度下延迟。

### [Looking Inward: Language Models Can Learn About Themselves by Introspection](https://arxiv.org/html/2410.13787v1)

原榜 [N523](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item523)。§2/Figs.1–2 按特意构造行为不同但同类能力的模型配对，后续采用内部扰动以区分任务成因。自预测优势不证明意识、外在行为可靠性或按推理轨迹透明。

### [Modeling Future Conversation Turns to Teach LLMs to Ask Clarifying Questions](https://arxiv.org/html/2410.13788v1)

原榜 [N524](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item524)。§§2–4/Fig.1 的两轮与原单轮对照按模拟回答者，使用开放域 QA，指令是否歧义和实际交互停顿须另验。

### [Learning Graph Quantized Tokenizers for Transformers](https://arxiv.org/html/2410.13798v1)

原榜 [N528](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item528)。§4–5/Fig.1 保 GNN 局部邻接聚合和 VQ 身份，节点任务的 robustness/有效结果受所用图族，码本共享不保证全局结构/边方向恢复。

### [BenTo: Benchmark Task Reduction with In-Context Transferability](https://arxiv.org/html/2410.13804v1)

原榜 [N531](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item531)。§方法/Fig.1/Table 1 计算 in-context transferability 后做 facility-location 选代表，比较完整和减量排名；选取模型和任务变化会失效，不省首次相关性计算。

### [Guided Reinforcement Learning for Robust Multi-Contact Loco-Manipulation](https://arxiv.org/html/2410.13817v1)

原榜 [N538](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item538)。§方法和有限台架任务分开示范生成、策略探索与机械接触条件；不同关节／门负载和平台不保证转用，复位/控制器与回退另核。

### [AgentOccam: A Simple Yet Strong Baseline for LLM-Based Web Agents](https://arxiv.org/html/2410.13825v1)

原榜 [N543](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item543)。§4/Fig.1/Table 1 把常规网页动作和结构化观察消费分开，回溯候选不能撤销真实系统提交。WebArena 模拟分不外推安全、账户或交易权限。

### [A Common Pitfall of Margin-based Language Model Alignment: Gradient Entanglement](https://arxiv.org/html/2410.13828v1)

原榜 [N546](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item546)。§3–4 与 Fig.1 把 margin 与各侧函数梯度和局部步长分开，给 toy 与实际 TL;DR 配置；减少缠绕的操作条件须按模型和任务验证，不由单 margin 签能力或标准优化收敛。

### [Active-Dormant Attention Heads: Mechanistically Demystifying Extreme-Token Phenomena in LLMs](https://arxiv.org/html/2410.13835v1)

原榜 [N550](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item550)。§方法及 Figs.1–3 分小 Bigram-Backcopy 可控模型和 Llama 观察，active/dormant 是局部行为类别，不能从相关同时性证明普适机制或删除 token 无损。

### [ORSO: Accelerating Reward Design via Online Reward Selection and Policy Optimization](https://arxiv.org/html/2410.13837v1)

原榜 [N552](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item552)。§3/Fig.1 分 reward 函数选择、policy 更新和独立 task reward，运行时间与 online 试错成本仍在；实验有限，外部目标定义及探索授权需审核。

### [Accelerating Codec-based Speech Synthesis with Multi-Token Prediction and Speculative Decoding](https://arxiv.org/html/2410.13839v1)

原榜 [N553](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item553)。§III-B/C/Eq.3–5 / Alg.1 的多步头先提议，有限候选上以一阶转移和 Viterbi 路径消除部分条件错配，后续 RVQ 层另由 NAR 处理。Table I 的 LibriTTS 质量/时间设定独立，对应近似 MAP 代理，非 target 验收或 exact sampling。

### [SimLayerKV: A Simple Framework for Layer-Level KV Cache Reduction](https://arxiv.org/html/2410.13846v1)

原榜 [N556](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item556)。§4/§5.1–5.2/Equations 1–3 用 prefill 末若干位置或首 decode 分别归类，其他层仍保全历史。§6/Table 1/6 的 LongBench 和阈值仅限原模型，注意显式暴露及随机访问的实现成本要另核，中段驱逐不能靠当前缓存恢复。

### [Adaptive Subsampling and Learned Model Improve Spatiotemporal Resolution of Tactile Skin](https://arxiv.org/pdf/2410.13847v1)

原榜 [N557](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item557)。精确 v1 PDF pp.4–9 / Figs.2–5 将传感器采样率、恢复误差和类别独立测量，UR5 压入 30 件日常物品/形状；小接触面积更适合原自适应策略，大对象在部分低观测点有相反结果。版位记录 HTML 未供、正文已由作者 PDF 恢复。

### [Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation](https://arxiv.org/html/2410.13848v1)

原榜 [N558](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item558)。§§3.1–3.4/Figs.2–3 的 SigLIP 连续语义与 VQ 图像码各用 adaptor，理解产文字、生成产图像 ID；§4.5/Table 5 共享语义 tokenizer 的消融有更好的图像生成分项，且 encoder 参数和分辨率等差异限制归因。1.3B 原构型、作者混训/计算记录和独立测试不外推任一视觉任务；代码及模型对象同家族。

### [Influence Functions for Scalable Data Attribution in Diffusion Models](https://arxiv.org/html/2410.13850v1)

原榜 [N559](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item559)。§§2–4 的概念上删除一笔数据与一次影响估计计算明确分责，CIFAR-10 生成及近邻等对照检验小模型代理；不能凭排序认证来源著作权或真的从新训练抹除数据。

### [How Numerical Precision Affects Mathematical Reasoning Capabilities of LLMs](https://arxiv.org/html/2410.13857v1)

原榜 [N565](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item565)。§§2–4/Table 1 对输入编码和数值位宽给上下界，对角线不是实际 BF16 大模型一律失败；形式模型与硬件数值舍入、训练能力另验。

### [\gamma-MoD: Exploring Mixture-of-Depth Adaptation for Multimodal Large Language Models](https://arxiv.org/html/2410.13859v1)

原榜 [N566](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item566)。§方法/Figs.1–2 以原 head 低秩作为选择 proxy，§实验按视觉任务和实际 FLOPs 看各档，数值秩与丢弃 token 质量须逐模型核。

### [VLM-Grounder: A VLM Agent for Zero-Shot 3D Visual Grounding](https://arxiv.org/html/2410.13860v1)

原榜 [N567](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item567)。§3.1–3.2/Fig.2 依已知相机、图像补充和 2D grounding 取得候选，再投影；数据集结果不能认证遮挡、真实机器人导航安全或完全几何。

### [PUMA: Empowering Unified MLLM with Multi-granular Visual Generation](https://arxiv.org/html/2410.13861v1)

原榜 [N568](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item568)。§方法分高层语义和精细条件通路，§实验把 T2I 多样性与图像条件控制测法分开，不从相同骨干推导语义、细节或 codec 可逆同强。

### [Improved Convergence Rate for Diffusion Probabilistic Models](https://arxiv.org/html/2410.13738v1)

原榜 [C630](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item630)。§3.1–3.3/Theorems 1–2 分每轨误差界、并行采样和估计误差，不能用理论工作量直接替端到端生成或不同硬件时延。原榜为 Cross，首次整窗由同 DOI 记录支持。

### [Probing the Latent Hierarchical Structure of Data via Diffusion Models](https://arxiv.org/html/2410.13770v1)

原榜 [C633](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item633)。§2.2–3 是随机层次模型和可控相关块，真实扩散数据后验为相关性诊断，不是源分布潜结构唯一识别或全域因果。原榜为 Cross。

### [From Gradient Clipping to Normalization for Heavy Tailed SGD](https://arxiv.org/html/2410.13849v1)

原榜 [C638](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item638)。§3.1–3.3 比期望界、高概率和收敛量，§4 只以限定配置支持趋势。正规化并不替所有稳定训练问题，步长、无穷方差假设、符号/归一形式各自对读。原榜为 Cross。

### [Improving Instruction-Following in Language Models through Activation Steering](https://arxiv.org/html/2410.12877v1)

原榜 [N62](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item62)。§2.2–2.3 从有／无约束的配对 prompt 求残差流平均差，保不同层和权重配置。§6/Fig.7 在 Phi-3 分层注入两个向量，按格式／长度和大小写／排除词两组检查。§7/Fig.8 的 Gemma 2 tuned→同尺寸 base，对已明示指令的 2B 有局部收益，9B 未见显著改进。附录质量评估还观察到轻微事实偏差，冲突约束、其他模型和输出语义要另验，严格格式仍需实际验证。

### [aiXcoder-7B: A Lightweight and Effective Large Language Model for Code Completion](https://arxiv.org/html/2410.13187v1)

原榜 [N220](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item220)。§III-B/Alg.1 四路仓内取样把内容、路径、文件依赖与随机邻接分开。§III-C/Fig.3 从函数的非根非叶语法节点所属片段取 span，固定终点落在行末，再沿用 PSM 或 SPM。§V-B–C/Tables IV–V 的 FIM 和 16K 跨文件比较呈语言差异。语法采样、仓内人口、tokenizer 和训练量同时变化，作者未用同基座同 token 预算单独量 SFIM 增量，不以分数证明局部正确或 IDE 端到端收益。

### [LLM-Rank: A Graph Theoretical Approach to Pruning Large Language Models](https://arxiv.org/html/2410.13299v1)

原榜 [N286](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item286)。§§3.2–4/Eq.7 从原模型取校准激活、按权重图传播中心性，在原 FFN 的成对矩阵维度做均匀删减，不更新权重。注意力本身未被图精确建模。§5.2/Table 3 的 Open-LLaMA-3B-v2 比较 L1 与 SliceGPT，高稀疏率时 FFN-only 的优势缩小，作者的一项解释是，达相同总稀疏率时 FFN-only 需在 FFN 裁得更多。§5.3 的理论 FLOPs 与时延未实测，分别核误差、实际可调用矩阵形状和端到端吞吐。

### [Think Thrice Before You Act: Progressive Thought Refinement in Large Language Models](https://arxiv.org/html/2410.13413v1)

原榜 [N342](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item342)。§3.1–3.2/Eq.3.4 分开强弱模型选轨迹、带初始草案的最终回答监督与作者定义的一致／信心项。§4/Table 1 在相同实验族分别对比反复提示、同数据 IFT 以及作者的一轮 DPO；多任务形状与 §4.5 的不同轮次收益说明追加推理预算的边际收益不齐。经验一致度、模型置信和正确性是不同量，无法将全结果归给一个损失项或当成任意任务的停止规则。

### [Multilinear Mixture of Experts: Scalable Expert Specialization through Factorization · v4](https://arxiv.org/html/2402.12550v4)

原榜 [R701](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item701)，对读 [v3](https://arxiv.org/html/2402.12550v3) 与 v4。相比 v3，v4 附 D–G 扩充 CP/TR 的秩、参数数、层级实现和 CLIP/较大模型对照。专家系数和实际通信路由仍区分，不以参数表达压缩推 GPU 端真实吞吐。

### [ActiveRAG: Autonomously Knowledge Assimilation and Accommodation through Retrieval-Augmented Agents · v2](https://arxiv.org/html/2402.13547v2)

原榜 [R703](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item703)，对读 [v1](https://arxiv.org/html/2402.13547v1) 与 v2。比 v1，v2 §§3.1–3.2/5.3–5.5 细化角色及有限 QA / self-consistency 校验；角色修改、模型改版和检索样本同时出现，不能把新结果归某单角色，更不授权执行。

### [LLoCO: Learning Long Contexts Offline · v2](https://arxiv.org/html/2404.07979v2)

原榜 [R719](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item719)，对读 [v1](https://arxiv.org/html/2404.07979v1) 与 v2。v1 §4.5 已有两 GPU 短 decode 对照，勿再当新值；v2 §4/Table2、§6 及 App 的额外 ICAE 比较明确同一请求只能选一 domain LoRA，压缩 payload 归具体 encoder/LLM。保不如 baseline 的 GovReport/MultiField，压缩训练及迁移费用独列。

### [Scaling Laws and Compute-Optimal Training Beyond Fixed Training Durations · v3](https://arxiv.org/html/2405.18392v3)

原榜 [R741](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item741)，对读 [v2](https://arxiv.org/html/2405.18392v2) 与 v3。v3 将规模实验与旧 v2 中小尺寸、重用中间 checkpoint 路径分开。§3 / Figs.8–9/Appendix A.2/B.5 的 1B 结果与 8B 局部预训练预算不同，不宣称 8B 全程或任意规模性能发展规律。

### [VideoTree: Adaptive Tree-based Video Representation for LLM Reasoning on Long Videos · v2](https://arxiv.org/html/2405.19209v2)

原榜 [R742](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item742)，对读 [v1](https://arxiv.org/html/2405.19209v1) 与 v2。v2 §5/Tables2–5 用按查询展开的树，另外报告 caption 和 reasoning 消费成本以及公开 7B/12B 的同任务变动。只替换分解报告增加的证据，不把旧树作新机制或不同分辨率的任务配平。

### [MagR: Weight Magnitude Reduction for Enhancing Post-Training Quantization · v2](https://arxiv.org/html/2406.00800v2)

原榜 [R746](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item746)，对读 [v1](https://arxiv.org/html/2406.00800v1) 与 v2。v1 已有 MagR 轮次与 RTN/OPTQ 时间对照；v2 §4.1/Table2 实测校准特征有效秩，App.A.3 Tables7–8 量化正则/步骤配置。预处理均值不是推理时新增 op，无全模型稳定、GPU 代际或无损担保。

### [A Theory for Token-Level Harmonization in Retrieval-Augmented Generation · v2](https://arxiv.org/html/2406.00944v2)

原榜 [R748](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item748)，对读 [v1](https://arxiv.org/html/2406.00944v1) 与 v2。v2 §§2.2–3.2/Table2/3 和 Apps.I/J 的输出分布差异、代理选择和双分支注意成本分开。所选位置共享生成历史不是两个独立答案的 rank，无法辨真值时保明确有来源原文。

### [LightPAL: Lightweight Passage Retrieval for Open Domain Multi-Document Summarization · v2](https://arxiv.org/html/2406.12494v2)

原榜 [R763](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item763)，对读 [v1](https://arxiv.org/html/2406.12494v1) 与 v2。v1 已有图和粗延迟；v2 §5.2–5.4/Tables2–6 明细不同底层检索及建图模型耗时，并分测 GPT-4 与人判关系。图边推断在索引时付费且依来源，局部召回指标不代总摘要质量。

### [ShadowLLM: Predictor-based Contextual Sparsity for Large Language Models · v2](https://arxiv.org/html/2406.16635v2)

原榜 [R773](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item773)，对读 [v1](https://arxiv.org/html/2406.16635v1) 与 v2。v2 Figs.6–9/17/Tab.1 加入全局重点与单层固定比例、预测 FLOPs 和真实端到端口径区分；训练校准 salience 与线上 predictor 是两套路径，稀疏度不能当吞吐。

### [Mixture of In-Context Experts Enhance LLMs' Long Context Awareness · v2](https://arxiv.org/html/2406.19598v2)

原榜 [R784](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item784)，对读 [v1](https://arxiv.org/html/2406.19598v1) 与 v2。v2 §5.5/Table7/App.C 在 10 对随机键值和已知位置上比较同规模预训有无 MoICE；这是旧后训练路线的新证据分支，未测大规模成长、实际算力收益或任意长文本。

### [Understanding and Mitigating Language Confusion in LLMs · v2](https://arxiv.org/html/2406.20052v2)

原榜 [R786](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item786)，对读 [v1](https://arxiv.org/html/2406.20052v1) 与 v2。v2 §6.2 / 附 A 的 token 语言识别区分 Latin/non-Latin，另列 beam 与 nucleus、指令调节和量化的边界。词级、行级语言错混仍受语言识别器和长度，不能推所有多语模型同一配置。

### [InferAct: Inferring Safe Actions for LLM-Based Agents Through Preemptive Evaluation and Human Feedback · v2](https://arxiv.org/html/2407.11843v2)

原榜 [R799](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item799)，对读 [v1](https://arxiv.org/html/2407.11843v1) 与 v2。v2 §5.2/Table2 和 Appendix/Table4 新报告既有预先复判代理的 ECE 与成本；只用家务/检索等安全人口。判断置信、需人反馈与实际操作权独立，不能给真实高风险动作认证。

### [Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach · v2](https://arxiv.org/html/2407.16833v2)

原榜 [R802](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item802)，对读 [v1](https://arxiv.org/html/2407.16833v1) 与 v2。v1 已有 Self-Route；v2 §5.5/Tables4–5 分给定段落提示和去除无上下文能答的子集，同一类结果随人口变。模型是否利用 parametric knowledge 只能间接测，不能称已消掉泄漏。

### [KOI: Accelerating Online Imitation Learning via Hybrid Key-state Guidance · v3](https://arxiv.org/html/2408.02912v3)

原榜 [R810](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item810)，对读 [v2](https://arxiv.org/html/2408.02912v2) 与 v3。v3 §§3.2–3.3、§4/B.3–B.6 把离线示范关键状态、在线探索及 reward 各自消融，Meta-World/LIBERO 模拟与常规真实机械臂实验分列，不能用 toy 训练效率签真实执行安全。

### [LinFusion: 1 GPU, 1 Minute, 16K Image · v3](https://arxiv.org/html/2409.02097v3)

原榜 [R830](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item830)，对读 [v2](https://arxiv.org/html/2409.02097v2) 与 v3。v3 Fig.20/Table18 对 PixArt-Sigma 保约四分之一旧 self-attention，和 SD-v1.5 直接替换、SD-XL 的部分质量退化分开；另分 DemoFusion 支持和外部控制附件。不重贴原 16K 标题实验，不能由选择率担保任意 DiT。

### [Adjoint Matching: Fine-tuning Flow and Diffusion Generative Models with Memoryless Stochastic Optimal Control · v3](https://arxiv.org/html/2409.08861v3)

原榜 [R834](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item834)，对读 [v2](https://arxiv.org/html/2409.08861v2) 与 v3。v2 已有相同损失与实验。v3 Proposition 2 证明改先写 lean adjoint 的积分方程，再对当前状态取条件期望及据此分解目标，不直接沿用 v2 对条件期望作时间微分。只保证明修订及原 Markov/平滑条件，不代算法收敛或实测提升。

### [Temporally Consistent Factuality Probing for Large Language Models · v2](https://arxiv.org/html/2409.14065v2)

原榜 [R842](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item842)，对读 [v1](https://arxiv.org/html/2409.14065v1) 与 v2。v1 已有 GPT-4 100 样本和 closed/open vocabulary。v2 的新增商用模型对读在附 A 给 Claude-3-Opus 的同类小样本与 Table 10，只能报告 temporal-factuality，成对样本不足不报其余一致性指标。商业模型个别生成表现不证普遍排名、训练原因或改进通用性。

### [TinyClick: Single-Turn Agent for Empowering GUI Automation · v2](https://arxiv.org/html/2410.11871v2)

原榜 [R894](https://web.archive.org/web/20241020160056id_/https://arxiv.org/list/cs/new#item894)，对读 [v1](https://arxiv.org/html/2410.11871v1) 与 v2。v2 §4.4–4.6/App.A Table5 把 845k 行训练来源、平均三组与几种 miss 分开；v1 已有多任务消融，因此仅用 v2 配置组成、显著性/失效附证。良性坐标定位非多步执行或页面写权限。

## 5. 缺口与下一步

**本窗终态保留项。** 下列缺失目录、受限工件和暂停来源不用于正面证据、Books 或无遗漏断言。取得同一窗口、同一身份的可读原件或明确恢复权限后，按对应来源定点重开。

- Anthropic、Google Research/DeepMind、Meta Publications、DeepSeek、Qwen 工件范围、Z.ai、Seed、Baidu 与 MiniMax 的同期全日期入口未复原。已读部分各自有停点，不能证明全域零命中。取得可读的作者日档、同版本公开记录或同期正文时，按[来源侧记](../_sources/daily-20241019/SOURCE_EVIDENCE.md)定点查缺。Meta 指定权重权限和已识别访问挑战保持停止，混元及相同身份仅在用户明确解除后重开。
- [论文侧记](../_sources/daily-20241019/ARXIV_EVIDENCE.md)保留原榜快照、官方 DOI 字段、被筛除样本及 exact vN 比较。DOI 与作者对象时间不会代替已知更早首证，固定 arXiv 版本也不会自动认证实现、性能或正确性。
- **窗外移交。** CogVideo #432 公开开 PR 是北京时间 10-19 01:13:47，补丁仅三语文档。Lingua #1/#2 归下一北京日，本日使用第一公开事件与同期初始树。Spirit LM v2 的提交 10-18T19:18:41Z 只给更晚公告下界，本日已经取实际可读的工件更改，后续版本按实际公告和差分读。上述事件不扩大本窗。

## 6. 复核

复核者：/root（原作者稿）及 /root/weekly_projects（后续四项新增，原稿作者不复核自己写的证据）。
结论：通过

独立对读 6 个机构／工程事件、109 个首次精确稿和 18 个指定旧版差分。复算原始 571/67/321 个位置、两个原榜字节等同的回放与 DataCite 1000/73/0 登记页，逐一核对正本候选的时间和原文位置。按应用、一般方法、证据不足、重复及暂缓主题抽查普通排除，复核有安全及重要修订信号的具名边界，未将其他宽榜条目作全量附件复审。恢复 N62/N220/N286/N342，另由非新增作者复核四个机制及其适用限制，收窄 LLM-Rank 的归因和 PTR 的损失，均已落实。工具与工件的正面判断按实际权限、测试边界及发布角色限缩。

Ch40 只加一段和来源标记，见 Distributed Optimizer 末、Distributed Checkpoint 之前。写前 7b362abee182…、实际 f634140fdce5…，索引 2243cf2a97c0… 未变。/root 非作者实际对读前后文和 exact §5.1–5.3，写前、写后确认均通过。 V3 格式、173 项研究测试、11 个本地引用和 Git whitespace 校验通过。独立全稿检查识别四项候选近界误排并已补入，新增命题及其日期、证据和 Books 判断待原稿之外的独立确认。
