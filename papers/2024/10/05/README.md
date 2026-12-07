# Daily Research — 2024-10-05

**规范：** V3
**窗口：** 2024-10-04 ～ 2024-10-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T21:48:53+08:00

## 1. 结论

- **重叠生成与精度。** Movie Gen 区分完成一个音频窗后传条件和每步融合已更新 latent；SageAttention 在量化前去掉 K 的公共特征偏置，保持同一非空行的实数 softmax。运行时仍须分验精度、质量和总时延。
- **编辑与服务。** Canvas 把触发、选区修改和评论评价拆开，Vertex 明确特定模型族的动态 LoRA 服务资格。
- **长任务和版本差额。** L-CiteEval 和 HELMET 分别验引用及长任务；PyramidKV、Preble、VideoPhy 的重要修订保留新增控制。原榜 490 New、61 Cross、376 Replacement。审阅 59 个材料家族，其中 15 深入、43 标准、1 关闭。Books 独立复核通过两处整合。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml) 10-03→10-08、[API](https://developers.openai.com/api/docs/changelog)、Canvas [作者全文](https://openai.com/index/introducing-canvas/)及 [官方产品宣布](https://x.com/OpenAIDevs/status/1841888057773134316)。 | 已检查 | 本窗公开 beta 和可读技术说明；RSS 早钟不足以证明早正文，见 §5。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 09-19→10-08、[API 变更](https://docs.anthropic.com/en/release-notes/api) 09-10→10-03→10-08。 | 受阻 | 当时完整研究目录空档未恢复。未获得独立的本窗 API 技术新原件。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/) 09-26→10-09，[Research 2024](https://research.google/pubs/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)与 [Vertex 10-04](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_04_2024)。 | 受阻 | Vertex 具日发布已证。Google Research 年目录无逐日证明；未申请已停止的 Google/OpenReview 身份。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[官博 p10](https://ai.meta.com/blog/?page=10) 10-02→10-04 Movie Gen→10-09、[作者原 PDF](https://ai.meta.com/static-resource/movie-gen-research-paper)与[项目](https://ai.meta.com/research/movie-gen/)。 | 已检查 | 原 PDF 可读；同日回放字节 429 即停，保旧版字节同一性的限制。 |
| SRC-QWEN | [作者目录 p5](https://qwenlm.github.io/page/5/)和[p6](https://qwenlm.github.io/page/6/)跨 09-19→11-12；原榜 R836 精确版本另校。 | 受阻 | 博客日期界定；完整历史权重／工程日索引不可得。 |
| SRC-DEEPSEEK | [首页](https://www.deepseek.com/)和[作者 API 日期](https://api-docs.deepseek.com/updates/) 09-05→12-10。 | 受阻 | 可界定 API，旧研究日目录无可证切片。 |
| SRC-MOONSHOT | [博客](https://platform.kimi.com/blog)、[具日 Changelog](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04 和[组织](https://github.com/MoonshotAI)。 | 已检查 | 已检查段在联网搜索和新版平台之间。 |
| SRC-TENCENT-HUNYUAN | 保持整源停点，未作网络请求。 | 受阻 | 用户解除后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[新闻 p3](https://www.zhipuai.cn/zh/news?page=3) 09-12→10-28、[API releases](https://docs.z.ai/release-notes/new-released)、[CogVideo PR](https://github.com/zai-org/CogVideo/pulls?q=is%3Apr%20updated%3A2024-10-03..2024-10-05)。 | 受阻 | #358 main 前窗；#389 在本窗后 5m45s 首公开。现研究索引无历史逐日证。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)、[2024 官方年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)两类型默认读 0、20、40；独立复核用官网 US locale 读至论文 40、博客 20 的停止页。 | 受阻 | 默认实 0／2；US 实 47／2（声明 52／31），可读字段日期本窗无条目，早邻三个具名身份另核原榜与当时公开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方发布](https://github.com/PaddlePaddle/ERNIE/releases)和[sitemap](https://ernie.baidu.com/sitemap-0.xml)。 | 受阻 | 晚期版本和 URL 不能重建当期研究目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)、[官方仓](https://github.com/XiaomiMiMo/MiMo)与[首代精确论文](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 登记的 MiMo 研究项目始自 2025。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[技术 Blog](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/MiniMax-AI)及双语 p9–10。 | 受阻 | 当期具日技术目录未恢复。 |
| SRC-ARXIV | [08:02:34Z 原榜](https://web.archive.org/web/20241004080234id_/https://arxiv.org/list/cs/new)内部 Friday；[01:10:41Z](https://web.archive.org/web/20241004011041id_/https://arxiv.org/list/cs/new)仍是 Thursday；DataCite 另作登记交叉检。 | 已检查 | 490 New、61 Cross、376 Replacement。旧版正文个别受限见 §5。 |
| SRC-OPENREVIEW | 定点核 FAN 的 ICLR 同题论坛，收到 Browser Challenge 即停。 | 受阻 | 仅留同核心身份与对读缺口；已明确停止的其他身份未重开。 |
| 表外：[DiVA](https://diva-audio.github.io/) | 定点读同族 07-26 作者主页、HF 公开历史和 10-04 arXiv 新对照。 | 已检查 | 精确角色与日期点见论文侧记。 |
| 表外：[Loong](https://yuqingwang1029.github.io/Loong-video/) | 定点查 v1、后来可读作者项目和旧 URL。 | 已检查 | v1 原链接现 404；当前项目页作同族旁证，不推早发布。 |
| 表外：[SageAttention](https://github.com/thu-ml/SageAttention) | 定点读 09-30→10-05 Git 历史与 arXiv v1。 | 已检查 | 只依据论文的首证角色，Git 对象不单证公开先后。 |

[来源停止和日期证据](../_sources/daily-20241005/SOURCE_NOTES.md) · [论文版本、去重和排除](../_sources/daily-20241005/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Movie Gen：音频扩窗的两种计算时钟](https://ai.meta.com/static-resource/movie-gen-research-paper) | 2024-10-04 | 同家族分开视频表征、编辑与音频；分段生成和逐步重叠融合改变状态依赖和质量代价。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成窗口与外部提交粒度可以分离) · 已独立复核分段和逐步扩窗状态边界 |
| [OpenAI Canvas beta：进入、选区修改和评论分开验](https://openai.com/index/introducing-canvas/) | 2024-10-04 | 明确选区和全稿改写使用不同路由，触发与评论另验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Vertex Model Garden：动态 LoRA 服务资格](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_04_2024) | 2024-10-04 | 公开服务增加 Llama 3.1 和 SDXL 动态 LoRA 资格。 1 + 1 + 1 = 3 | 已关闭 | 仅报告 |
| [House of Cards：少量 FFN 行的幅值作用](https://arxiv.org/html/2410.01866v1) | 2024-10-04 | 对 gated FFN 中间态的来源逐行处理，可以分开激活位置和造成偏置的权重。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [NEAT：适配器参数化权重变化](https://arxiv.org/html/2410.01870v1) | 2024-10-04 | 冻结预训练权重后，可用对权重本身的非线性映射代替固定秩的两矩阵更新。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DnD：空间位置与该位置的码层自治](https://arxiv.org/html/2410.01912v1) | 2024-10-04 | 图像的多个残差码可在空间 token 与同位置深度两级分别自回归。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TSMC：为部分数学解校准未来奖励](https://arxiv.org/html/2410.01920v1) | 2024-10-04 | 逐步重分配样本与只在完整答案后排序相比，可测有限生成预算及估计偏差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MARPLE：同一事件不同模态的分段推断](https://arxiv.org/html/2410.01926v1) | 2024-10-04 | 在普通家庭模拟中分别验观察逐步到达、因果判断和人类参照。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CHASE-SQL：多候选分工与成对选择](https://arxiv.org/html/2410.01943v1) | 2024-10-04 | SQL 候选质量与选中正确候选的能力可以在同任务下分开诊断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TypedThinker：生成方式分组与保留相异解](https://arxiv.org/html/2410.01952v1) | 2024-10-04 | 按推理方式生成候选并学习选择，受测题型暴露四类样本的互补。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [人反馈可靠度：来源分层和多评委分歧](https://arxiv.org/html/2410.01957v1) | 2024-10-04 | 可将训练对中标签、任务标准、人际主观性拆开，并核去噪扰动的误判。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [多语视觉检索：给同目标语区分原生和翻译描述](https://arxiv.org/html/2410.02027v1) | 2024-10-04 | 人译和机译可保持句义，却不一定覆盖目标语言的人更常写的观测概念。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [EMMA：让 instruction 条件化视觉向量](https://arxiv.org/html/2410.02080v1) | 2024-10-04 | 对齐不是每张图固定一次，用户问题进入轻量前置融合会改变视觉通道选择。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CentroBind：锚点可以由可用模态共同定义](https://arxiv.org/html/2410.02086v1) | 2024-10-04 | 固定锚点的同一域对齐可能丢其他模态关系，中心构造可有条件提供互补样本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RLEF：真实执行反馈对照随机反馈](https://arxiv.org/html/2410.02089v1) | 2024-10-04 | 纠错学习与增大样本集合可以在固定样本数和相同底座下分别比较。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [EC-DiT：专家选 token 改变图文计算分配](https://arxiv.org/html/2410.02098v1) | 2024-10-04 | 对非自回归扩散的已知全序列，固定 expert capacity 可将不同数量的专家计算分给各 token。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [L-CiteEval：答案指标与引用回源率](https://arxiv.org/html/2410.02115v1) | 2024-10-04 | 相近答题效果掩盖所用证据支持范围，既验正确性也分别验引用。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [绝对位置长度外推：从模型可表示到被理想学习选中](https://arxiv.org/html/2410.02140v1) | 2024-10-04 | 可写出受限模型表示的函数，与训练长度能决定未来函数是两个问题。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [视觉 BPE：高频邻接码组合需先定义空间连续性](https://arxiv.org/html/2410.02155v1) | 2024-10-04 | 在已量化视觉格上用逐频选对形成变长单元，在同一有效长度预算里可以保留局部结构。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoT 理论：多步示例的支持与噪声限制](https://arxiv.org/html/2410.02167v1) | 2024-10-04 | 分开模型如何从训练任务学到中间状态，及新任务的示例有何可辨性。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HCMA：多级转交与拒答改变选择风险](https://arxiv.org/html/2410.02173v1) | 2024-10-04 | 按输出置信选择回答、转交或拒答，使误答率应与 coverage、调度费用分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CodeJudge：把静态解释与隐藏测试分开验](https://arxiv.org/html/2410.02184v1) | 2024-10-04 | 无测试时可以用解释化分类做诊断，必须对照执行定义才能证语义可靠。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [POSIX：固定响应下的等意提示扰动](https://arxiv.org/html/2410.02185v1) | 2024-10-04 | 改 prompt 的影响可按同 output 的归一 likelihood 测，而非归为下游总体质量。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [GPM：反对称分数容许循环偏好](https://arxiv.org/html/2410.02197v1) | 2024-10-04 | 成对偏好可以由每个回答的向量和双线性比较表示，减少重复编码。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#reverse-kl-会把找到高奖励收缩成单一路径) · 既有循环偏好、反对称比较与采样目标 |
| [逻辑一致性：交换、否定、三项相容](https://arxiv.org/html/2410.02205v1) | 2024-10-04 | 成对分数高不等跨请求的 preference graph 完整一致，需分别测三种不变量。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CodePMP：从代码数据预训练偏好评估](https://arxiv.org/html/2410.02229v1) | 2024-10-04 | 先获得合成偏好预训练，再用任务偏好监督后训练，考查训练量与准确率的独立影响。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [离散扩散收敛：拆 score error 和步进误差](https://arxiv.org/html/2410.02321v1) | 2024-10-04 | 有限状态下的反向过程误差与离散求解可按不同项审计。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [AlphaEdit：只允许不扰动已保留键方向的局部编辑](https://arxiv.org/html/2410.02355v1) | 2024-10-04 | 将更新约束到保留键子空间的正交补，分辨局部输出保持与完整模型行为。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SageAttention v1：量化前 K 平移与 P·V 精度分路](https://arxiv.org/html/2410.02367v1) | 2024-10-04 | 整组 K 减同一向量只给每个 query 行加公共偏移，可降低低精度投影之前的动态范围。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#数值与实现边界) · 已独立复核单段写入 |
| [APG：把 CFG 方向分解后重权](https://arxiv.org/html/2410.02416v1) | 2024-10-04 | 过饱和可能由平行分量放大，正交分量与 guidance 更新的额外费须单验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CDE：近邻改训练负样本或建库向量](https://arxiv.org/html/2410.02525v1) | 2024-10-04 | 将相关语料中的混淆项用于 contrastive batch，另外把背景表示写到编码输入。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ICR：把上下文注意力读作重排代理](https://arxiv.org/html/2410.02642v1) | 2024-10-04 | 固定候选集合时可降低额外生成次数，但需校准位置和本底分数。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ProLong：把 CPT 长语料和 SFT 窗口分开验](https://arxiv.org/html/2410.02660v1) | 2024-10-04 | 同一底座在若干长任务上区分数据混合、训练长度及评价程序，比只验 NIAH/PPL 更有区分力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GUD：基、先验和逐分量的噪声状态](https://arxiv.org/html/2410.02667v1) | 2024-10-04 | 相同标量 clock 不是唯一扩散日程，按维度 SNR 改变条件和恢复顺序。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiVA v1：双盲使用偏好与损失分支新对照](https://arxiv.org/html/2410.02678v1) | 2024-10-04 | 同一语音助手上区分响应分布蒸馏与输入对齐，各比只开一个目标的失败。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [HELMET：长上下文须分真实应用与简单检索](https://arxiv.org/html/2410.02694v1) | 2024-10-04 | 单 needle 成功和若干现实任务尺度不同，任务顺序也影响长度选择。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Selective Attention：旧位置的扣分由更早位置累计](https://arxiv.org/html/2410.02703v1) | 2024-10-04 | 在完整 causal history 内，给历史位置的持续扣分可作为全量 softmax 之前的选择路径。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [错误探针：答案 token 有局部信号但跨任务退化](https://arxiv.org/html/2410.02707v1) | 2024-10-04 | 分开 exact answer 位置上的可读表示、实际输出行为和迁移到不同错误型。 3 + 1 + 2 = 6 | 标准完成 | 仅报告 |
| [LLaVA-Video v1：合成视频数据混合与同答量级的实证](https://arxiv.org/html/2410.02713v1) | 2024-10-04 | 在固定 OneVision 底座和视频表示下，新增数据混合的逐项比较，以及控制问答和字幕数量的两组数据比较。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [UncertaintyRAG：按 span 分布选择检索训练人口](https://arxiv.org/html/2410.02719v1) | 2024-10-04 | 局部条件似然的 SNR 匹配是文档块相似度代理，训练数据与部署使用可分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Adaptive Compute：预测再抽一次能否更好](https://arxiv.org/html/2410.02725v1) | 2024-10-04 | 将完整答复排序与部分生成中判断重启价值拆开，可调度不同采样费用。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [IDentIfy：文档混模态检索与段落定位分责](https://arxiv.org/html/2410.02729v1) | 2024-10-04 | 合并多个图文 passage 的 document representation 后，仍可单独定位证据段。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [图文预训练字幕：原始与合成可能互补](https://arxiv.org/html/2410.02740v1) | 2024-10-04 | 短／密合成字幕和原 AltText 在不同模型消费者中作用不一致。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AVG-LLaVA：用任务条件动态定视觉粒度](https://arxiv.org/html/2410.02745v1) | 2024-10-04 | 压图像 token 的决定可依指令和图，较粗有效不意味着所有细节可舍。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LintSeq：合成编辑序列训练代码候选多样性](https://arxiv.org/html/2410.02749v1) | 2024-10-04 | 同一最终程序可经不同分步 diff 输入监督，区别一次生成和受控编辑。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Loong：渐进长度、损失再权和推理重编码](https://arxiv.org/html/2410.02757v1) | 2024-10-04 | 分钟级输出的错误累计可分训练对齐与 inference video token 修正，需分报。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VLM 表示探针：从被观察对象的局部抑制回归](https://arxiv.org/html/2410.02762v1) | 2024-10-04 | 解码词表投影给图像已有对象线索，却不意味着通用语义真实性。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Vinoground：短视频的顺序反事实](https://arxiv.org/html/2410.02763v1) | 2024-10-04 | 配对内容尽量相同但时间顺序／变化反转，以查能否区分而不是识别静帧。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DynamicIR v4：时间词面偏置的新增对照](https://arxiv.org/html/2305.18952v4) | 2024-10-04 | 在增量语料中区分真实更新能力与查询／文档共用时间词的捷径。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Latte v3：在潜状态混合中另加局部精确支路](https://arxiv.org/html/2402.17512v3) | 2024-10-04 | Latent 状态与局部标准注意力可由同一个归一门组合并独立付费。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [BinaryDM v4：按去噪块位置限制 EBB](https://arxiv.org/html/2404.05662v4) | 2024-10-04 | 保同模型比较可区分两端、中央或全层加额外精度的实际影响。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [TURNIP v3：把单序列及半确定调度效应分开](https://arxiv.org/html/2405.16283v3) | 2024-10-04 | 在相同运行时中可局部验证可执行任务排序失去多少空间。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [PyramidKV v3：把层预算的时间份额拆开](https://arxiv.org/html/2406.02069v3) | 2024-10-04 | 把层级 cache 分配、token selection 和实际生成负担分项衡量。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VideoPhy v2：增测 CogVideoX 和物理失败反例](https://arxiv.org/html/2406.03520v2) | 2024-10-04 | 在已有 benchmark 中验证加入新基线后，语义遵从与物理一致仍有差距。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Speculative Sampling v2：补旧 GPU 的 GPU 计时对照](https://arxiv.org/html/2406.11016v2) | 2024-10-04 | 在显存更小的 RTX 2080 Ti 另测 exact 与 sigmoid profiling 的准确性／时间。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Preble v2：补相同调度法在新版 backend 上的对照](https://arxiv.org/html/2407.00023v2) | 2024-10-04 | 早版的 prefix-aware 机制增加实际 backend 版本限定，减少用旧内核作代理的歧义。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [INPO v3：补指令模型起点的后训练对照](https://arxiv.org/html/2407.00617v3) | 2024-10-04 | 用另一个 8B 指令 checkpoint 对照已有 SFT 起点中的偏好学习差异。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Lookback Lens v2：对照隐藏态和 Attention 输出](https://arxiv.org/html/2407.07071v2) | 2024-10-04 | 把跨层读出效果与原有 attention-weight ratio 预测分开。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [SORSA v4：把对角乘法融到低秩因子](https://arxiv.org/html/2409.00055v4) | 2024-10-04 | 较快表达式与正交正则的数学性质需要各自验收。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Meta Movie Gen：音频扩窗的两种计算时钟](https://ai.meta.com/static-resource/movie-gen-research-paper)

[同日公告](https://ai.meta.com/blog/movie-gen-media-foundation-models-generative-ai-video/)指向作者原技术报告，实取可读 PDF 12,771,737 B。§3.1.1/§3.1.6 的 8 倍时空压缩及 2×2×1 patch，对 256 帧、768² 视频导出 73,728 视觉 tokens；并行 self-attention 每 rank 用本地 Q、聚合全局 K/V，显存和通信另付。这并非 1080p 上采样的 token 数。§5.1.2–4/F26 把图像编辑、非编辑 T2V、伪对和 clean target 分阶段用于视频编辑训练，成对人评不隔离每组件因果。§6.1.3–5 的 30 秒原始音频窗和扩展另算。段级 AR 完成一个窗后交重叠音频条件，可在每步借上窗轨迹；multi-diffusion 同噪声时刻各解一步，再加权融合已步进的状态供下一步共用。T31 对直接拼接的 video-to-SFX 同步差 +5.6±11.9 跨零；T37 不同扩窗方法和权重的结果随指标变化，one-shot 对照在该表同一 SGen 测试集直接生成整段；该设置不能代表任意更长片段。技术报告证据限所测，未验证实时、任意长度质量或完整工件发布。

### [OpenAI Canvas beta：进入、选区修改和评论分开验](https://openai.com/index/introducing-canvas/)

[官方宣布](https://x.com/OpenAIDevs/status/1841888057773134316)的 snowflake 为 10-03T17:08:28.255Z，[本窗早回放](https://web.archive.org/web/20241003182141id_/https://openai.com/index/introducing-canvas/)见原正文。美国日期标 Oct3，beta 实际公开角色归北京时间 10-04；当前 RSS 早钟独立隔离。Training the model to become a collaborator 小节说明有选区做针对性修改，未选区偏向重写，用户可编辑或恢复历史。使用 o1-preview 等合成监督做 GPT-4o 后训练。20+ 内部自动评测的写／码触发策略有不同误报代价；83% 与 94% 是受测触发指标，baseline 对 prompt 敏感。18% 属 targeted edits 相对提示基线，30% 评论 accuracy 与 16% quality 属另外的人评；不可拼成整站正确率。仅报告 beta 的训练接口与评价，不推多人版本合并、事务或普遍质量。

### [Vertex Model Garden：动态 LoRA 服务资格](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes#October_04_2024)

官方 10-04 Release Notes 以日为粒度记录两模型族，未给日内时刻。早期 [SDXL 示例](https://cloud.google.com/blog/products/gaming/making-concept-art-with-vertex-ai-model-garden)在部署时给定 PEFT checkpoint；当前 [Notebook 索引](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/model-garden-published-notebooks/model_garden_advanced_features)只能辅助定位，未获可绑定 10-04 的 adapter 请求工件。保当日兼容角色，不推早期相同接口、各型号、隔离及吞吐。同期 Prompt Guard／Flux 上架和 GPU 样例是既有技术商品可用性，未见独立机制。

### [House of Cards：少量 FFN 行的幅值作用](https://arxiv.org/html/2410.01866v1)

New #33。§2.2–2.3 的早层 BOS、F1–3/T1，只有相关层的 up/gate 两个投影做置零／仅留，不能把整模型余下权重用少数行替代。§3 dropout 从高到低调度并结合 LoRA；基线、零样本及生成质量按所测 checkpoint 报，不能因局部消融认定预训练期间只有这些行学习。

### [NEAT：适配器参数化权重变化](https://arxiv.org/html/2410.01870v1)

New #35。§4.2–4.3、§5 与 §6；正向构造离线训练得到的适配更新，不由近似表达能力证明任意优化可达或更快。受测视觉/语言 split 各有参数量及预算，需区分适配网络参数和 materialized 模型权重。

### [DnD：空间位置与该位置的码层自治](https://arxiv.org/html/2410.01912v1)

New #44。§2.2–2.4/F3/4/T1 与 §3 F2。同 backbone 的深码和重建实验不等只增加放出空间 token，码层串行也要付延迟。丰富文本图片仅显示恢复与受测生成可行，不认证参数相同即质量普适。

### [TSMC：为部分数学解校准未来奖励](https://arxiv.org/html/2410.01920v1)

New #48。§3.1–3.4 F1/Eq.5–10，twist 估计终端奖励的条件值，用来可见推理步骤的 proposal/重采样；需要终端验证和训练估计数据。§4/T1 Figs.2–4 以 Llemma-7B 与 DeepSeek（§4.1／T1 数据行写 7B，表题写 8B）、GSM8K/MATH500 检测重权 estimator 的偏差/方差，有限准确率不证明自动过程正确，步骤和总 samples 代价分别计。

### [MARPLE：同一事件不同模态的分段推断](https://arxiv.org/html/2410.01926v1)

New #51。§§3–5/F2–3 的 replay、观察可用范围与程序生成角色，§实验按不同模态和早答判断比较。少数模拟活动中的行为、知识和观察控制不能证普遍物理因果或部署风险。

### [CHASE-SQL：多候选分工与成对选择](https://arxiv.org/html/2410.01943v1)

New #58。§3.3–3.5、§4.1–4.4，T1/T4/T5 和 Figs.2–3。对普通 BIRD、Spider benchmark，生成路径对重合正确解、complexity 和理想选项上界有实测，成对 selector 另验。同任务测试数据库里等值、不等真实查询语义和生产数据权限。多生成及准备候选的运行费用独立。

### [TypedThinker：生成方式分组与保留相异解](https://arxiv.org/html/2410.01952v1)

New #66。§3.1–3.2/F2/3 的 implicit policy、成功样本 explicit memory、§4.2 的交叠和数据。类型标签是 prompting/监督目标，有限 benchmark 改善不意味着模型真正有相应内部能力或任意搜索样本可用。

### [人反馈可靠度：来源分层和多评委分歧](https://arxiv.org/html/2410.01957v1)

New #70。§2 F3、§3/T3/T4、§4 清洗与重训；委员会与个别人工注释角色分开。25% 是在选定 HH-RLHF 上评委同原标签的低一致统计，并非被独立证明错误比例。此前 10-02 日报的 Elephant 是另一作者家族和清洗，不合并。

### [多语视觉检索：给同目标语区分原生和翻译描述](https://arxiv.org/html/2410.02027v1)

New #102。§3.2、§4/T1、§5/T2–3，原生德语与译文同语指标、翻译来源及 augmentation 控制各有角色。限定 XM3600 等图像人口和 paired 检索，不作普遍文化或翻译质量排名。

### [EMMA：让 instruction 条件化视觉向量](https://arxiv.org/html/2410.02080v1)

New #132。§§3.1–3.2/F2/3/5/6 与 §4。新增 adapter 与稳定视觉 backbone 分担条件，层分析与描述偏好只是代理，幻觉或分数报告受模型和任务。额外视觉/文本交互不能从少量新增参数推完全无开销。

### [CentroBind：锚点可以由可用模态共同定义](https://arxiv.org/html/2410.02086v1)

New #137。§2.2–2.3、§3.1–3.2 理论和 §4/F2 对比固定 anchor、中间共同表征与同时观测。结论绑定分布／采样条件，不能由单个中心估计认证通用模态补全、失衡处理或数据量可比。

### [RLEF：真实执行反馈对照随机反馈](https://arxiv.org/html/2410.02089v1)

New #139。仅良性竞赛代码。§2.1–2.2、§3.1/3.3–3.4 T2/T3 和 F3/F4。公共测试供推理时反馈，隐藏测试作最终标准；每轮视为一个采样，未训基座多轮可退步，真实 vs 随机反馈失效差异支持特定错误修复。fixed attempts 不等实际 tokens、执行时间或开发环境安全，模型／训练域和双测试人口分别保。

### [EC-DiT：专家选 token 改变图文计算分配](https://arxiv.org/html/2410.02098v1)

New #146。§2.2–2.3/F2、§3/T1–2 和同 compute 质量图。文本 cross-attention 路径与视觉 patches 要分开，专家各在当前序列选 token 可交叠，不能从全序列 MoE 路由推出 causal 在线可用、每 token 等费或得到实际负载均衡。总参数/激活参数及所测时间不互推。

### [L-CiteEval：答案指标与引用回源率](https://arxiv.org/html/2410.02115v1)

New #157。§3.1–3.2/F2–3、§4/T2–4，11 项 8K–48K 任务及局部稀疏/集中证据读取，auto citation 的 chunk 粒度和守真选择受基准。原 RAG 策略可改善引用而部分答案质量下降，不把所有开闭模型差归预训练记忆、真实输出也要核引句是否蕴涵。

### [绝对位置长度外推：从模型可表示到被理想学习选中](https://arxiv.org/html/2410.02140v1)

New #170。§2–3 定义 causal Transformer/可学 APE、理想基于范数的模型选择和 limit transformer 可辨识，§4 C-RASP 的充分性、受通信复杂度的表达边界都受形式任务。§5 Fig.1 小规模长度≤50训练，51–100及101–150外推对照 APE/NoPE，不从理论推出 SGD 或自由位置 shift。

### [视觉 BPE：高频邻接码组合需先定义空间连续性](https://arxiv.org/html/2410.02155v1)

New #182。§§2–4/F1–2、§5 小模型和训练人口；二维 Markov 情形与自然图像特征不同，逐轴排列和边界会影响 merges。重建、训练长度和多模态理解结果不能互推，词表与视图位置需共验。

### [CoT 理论：多步示例的支持与噪声限制](https://arxiv.org/html/2410.02167v1)

New #191。§2.1–2.4 与 §3 的结构化状态、非线性 attention、样本和梯度条件，§实验的有限族验证。允许局部示例噪声仍要满足作者的分布条件，所证模型不替代大模型、任意自然语言和可见链的忠实性。

### [HCMA：多级转交与拒答改变选择风险](https://arxiv.org/html/2410.02173v1)

New #196。§4.1–4.4/F1–2、§5/F3/T1。小标集合拟合 token 概率变换、同模型 Llama3 8B/70B/405B 的 MMLU Pareto。误差条件在实际应答上，20% abstention 下模型集合对照不可当全需求准确率或严格概率保证。TruthfulQA 高 abstention 的局部零错不足以承诺漂移和真实生产风险。

### [CodeJudge：把静态解释与隐藏测试分开验](https://arxiv.org/html/2410.02184v1)

New #200。只作普通代码 benchmark；§3.1–3.2/F2/T2 与 §4。无测试的评委根据缺陷 taxonomy 给局部解释，评价真实标签仍受所用数据/任务。静态评委与 parser 或正确可执行程序不是同一权限，不能批准实库修改。

### [POSIX：固定响应下的等意提示扰动](https://arxiv.org/html/2410.02185v1)

New #201。§3.1–3.3/F1、§5/T1–3。对已有分布样本的分数变动依定义的等意替换、模板、改写、tokenizer 与测量选择；多选和开放输出对变体强弱不同，few-shot 对照是有限，校准/语义一致性和最终答案准确率继续分开。

### [GPM：反对称分数容许循环偏好](https://arxiv.org/html/2410.02197v1)

New #206。§4/4.1 skew-symmetric block 与表示范围、§5.1–5.2 训练目标；两侧交换概率互补，容许循环但不会生成一致全序。O(K) 编码后若枚举全 pair 仍有 O(K²) 廉价打分。§6/T1–3 造循环与 RewardBench 实验协议不同，判卷与人类主体差异另验。

### [逻辑一致性：交换、否定、三项相容](https://arxiv.org/html/2410.02205v1)

New #214。§2.1–2.3/F2–3、§3/T1 与 §4。负例、比较图的渗漏和训练/未用题区分；人类评委与单模型自评不是永恒真值。传递性适用有意为总体可排序的关系，不强行消除真实循环偏好。

### [CodePMP：从代码数据预训练偏好评估](https://arxiv.org/html/2410.02229v1)

New #226。仅良性代码数据及数学逻辑评测；§3.1–3.2/F2、§4.1–4.2/T1。合成正负配对有生成器和数据偏差，奖励准确率、policy 行为和 bench 提升各自记，不将规模或自动标签本身当真实性。

### [离散扩散收敛：拆 score error 和步进误差](https://arxiv.org/html/2410.02321v1)

New #277。§§3–5 的有限马尔可夫状态、score 近似和时间步定义，§6 的 true、auxiliary 与 tau-leaping 过程区别。只採定理条件中的散度/复杂度界，不把 bound 当实测语言生成 NFE 或加速。

### [AlphaEdit：只允许不扰动已保留键方向的局部编辑](https://arxiv.org/html/2410.02355v1)

New #292。§§3.1–3.3、§4/T1–3，SVD 划近零特征值，固定保留 key 的线性层乘积可不变至估计误差；实际表示/keys、层尺度、后续查询和连续编辑分布都改变。COUNTERFACT 等给效率、泛化、specificity、fluency，不以局部无干扰许全部预训练知识无损。

### [SageAttention v1：量化前 K 平移与 P·V 精度分路](https://arxiv.org/html/2410.02367v1)

New #297。§4.2/Eq6、§4.3–4.6/Alg.1、§5/T1/T3/T6/T10–11。保持每行合法 key 的同向量才使 softmax 不变，K tile 各自改中心不能不恢复便直接归约。QK 是 INT8 per-token/per-block 另选，P·V 可用 FP16 输入和 FP16 累加，或选 INT8 支路；在部分受测层后者误差更大。RTX 4090 等 kernel 或模型测试按各自受测口径，不当所有精度／GPU 兼容或网页端净速。

### [APG：把 CFG 方向分解后重权](https://arxiv.org/html/2410.02416v1)

New #316。§4/F2–3 将 guidance 在 conditioned prediction 方向分解，有 projection、norm clipping 与 momentum；§5 EDM2 等图像对照高 guidance 局部支持。不能把方位诊断当所有 sampler 仍同分布，也不能由单配置产出批准高 guidance 普适。

### [CDE：近邻改训练负样本或建库向量](https://arxiv.org/html/2410.02525v1)

New #369。§4.1–4.2、§6/T1–2/F3–4。分簇构造难负样本须处理 false negative；另一分支将语料样本经 M1 编成上下文再合给 M2，支持无 corpus 的空上下文；两分支可独立比较。离线样本选择、向量刷新、MTEB／缩小 BEIR 范围分别保存，不能由文档嵌入改好认证下游回答。

### [ICR：把上下文注意力读作重排代理](https://arxiv.org/html/2410.02642v1)

New #422。§3.1–3.3/F2 计算文档和 query attention，去背景并按 token 归一，§4 受测 retriever/population 和预算限制。不由注意力分数签答案源或因果；只做排序不代表候选 recall 或端到端 RAG。

### [ProLong：把 CPT 长语料和 SFT 窗口分开验](https://arxiv.org/html/2410.02660v1)

New #433。§§2–5 T1/T4 Figs.1–4；短语料比例、书和仓库的收益按任务互有差异。部分短指令 SFT 提升选定长任务，长训练窗与 128K/512K 测试不是一回事，40B CPT 与外模型不同数据/配方都没有一项等量控制。作者处理能力不是可用系统长度或部署保证。

### [GUD：基、先验和逐分量的噪声状态](https://arxiv.org/html/2410.02667v1)

New #436。§4.1–4.5/Eq18–20 与 §5/F1–5。固定同一端点且共用逐维 schedule 才视为同一对角路径的重参数化，改相对分量 clock 是现问题的新路径。有限高斯 OU 模型、PCA/FFT/列与小图像的效果受训练 noise-state 区域限制，不是任意条件、离散 solver 或固定预算收益。

### [DiVA v1：双盲使用偏好与损失分支新对照](https://arxiv.org/html/2410.02678v1)

New #442。[07-26 作者项目原页](https://raw.githubusercontent.com/diva-audio/diva-audio.github.io/f3acb6286aa596da15634ed365841d4d37f28ae9/index.html)已包含跨模态蒸馏、语音 QA、翻译和情绪对照，[早 HF 工件](https://huggingface.co/api/models/WillHeld/DiVA-llama-3-v0-8b/commits/main)独立佐证同家族。v1 §5.2/F6 补 53 人、522 点的双盲偏好，§6/F7 和 A.2 把只做 output distillation 和只对齐输入 token 分开；FastText 在指定翻译场景识别目标语的 1.4% vs 完整 74% 只作遵循提示的代理，与内容准确和方言覆盖分开。双盲偏好、token 接口和实际 ASR 指标不能相互替代。

### [HELMET：长上下文须分真实应用与简单检索](https://arxiv.org/html/2410.02694v1)

New #450。§2.1–2.3 T3/T4、§3 的任务族、prompt 控制和分长度图。7 类、基于适配评价协议，RAG、reranking、QA、ICL 等互不等价；具体模型和空答案处理不能当所有长上下文效果。与 ProLong 共享评价工件，但这一来源是 benchmark 的独立证据身份。

### [Selective Attention：旧位置的扣分由更早位置累计](https://arxiv.org/html/2410.02703v1)

New #453。§3.1–3.3 Eq1/F2，利用选定 head、ReLU、BOS/对角豁免与延后一位累加，另 §4 依据累计压制讨论 pruning。它先改变模型权重分布，裁剪分支另外约束容量/质量；训练近似和额外状态不保证本地 kernel 默认或任意恢复。

### [错误探针：答案 token 有局部信号但跨任务退化](https://arxiv.org/html/2410.02707v1)

New #455。§3.1–3.4/F2/T1、§4 的跨任务矩阵、后续不同错误型局部测试。标签条件的 exact answer 定位是离线输入，probe AUC 不能直接作为未知真值，明确跨数据失效。内部表示存在某答案不授其因果可控或真实部署正确性。

### [LLaVA-Video v1：合成视频数据混合与同答量级的实证](https://arxiv.org/html/2410.02713v1)

New #459。[北京时间 10-03 的作者原博客](https://github.com/LLaVA-VL/blog/blob/c7baa86c149dd3858129388de89ee033987c42fe/2024-09-30-llava-video/index.html)已披露逐帧差别化 pooling、视频来源、指令样本类型和总体 benchmark，不在本日重复评分。精确 v1 §4.2/T3 在同一 LLaVA-OneVision(SI)、视频表示 (64,679,1,2) 下逐项加入训练数据，Hound → 加 178K 的 VideoMME 无字幕 54.1→63.2，再加入三份 QA 数据的同列反降到 61.9。§4.3/T4 第 1 组保持 900K 开放问答，caption 数仍不相同（Hound 900K，178K 数据 178K）；第 2 组把两边列为 40K caption／40K 开问／19K 多选，部分 QA 来自公共任务数据，两侧仍有来源和标注差异。T4 的两个配对中 EgoSchema 分别退 1.2／3.1 个百分点，因而不能从平均数据密度推出普遍质量、独立视觉真值、或数据来源的单因果。只记录增量实验，模型与数据渠道实际开放时间另证。

### [UncertaintyRAG：按 span 分布选择检索训练人口](https://arxiv.org/html/2410.02719v1)

New #461。§3.1–3.3 F1/2、§4。作者在选定长上下文与 corpus shift 上做对照，SNR 用于构造训练样本及 retrieval，不能把体系识别力当真实答案的 calibration 或所有领域无需适配。

### [Adaptive Compute：预测再抽一次能否更好](https://arxiv.org/html/2410.02725v1)

New #464。§3.1–3.2 定义 win/tie token/proposal 和 early pruning；§4 T1–2、局部温度与 samples。Llama 3.1 8B 配 50k LMSYS prompts／模型裁判产生 on-policy 偏好，70B/同外部模型不是当前受测费用。平均次数不能当单请求上限或相同总 token／延迟，亦不以置信保证换到正确答案。

### [IDentIfy：文档混模态检索与段落定位分责](https://arxiv.org/html/2410.02729v1)

New #465。§3.2–3.3/F2、§4。文档向量与段落重排读的是两个证据范围，图、表、文字合入需要同视图编码和 query 支持；受测召回指标不证明文档真实内容和答案。索引持久、追加重排均计费。

### [图文预训练字幕：原始与合成可能互补](https://arxiv.org/html/2410.02740v1)

New #471。§3.1–3.3/F3–6 与 §4 的 CLIP、VLM、扩散三种训练对照。保持数据人口和生成 caption 预算各自范围，同一效果缺人工真值时不将对齐指标视作准确。模型特有偏好不能当统一最优混料。

### [AVG-LLaVA：用任务条件动态定视觉粒度](https://arxiv.org/html/2410.02745v1)

New #476。§3.1–3.2 F2/F4、§4。多级 pooling 的候选和用既有模型反馈教 router 另计成本，AI2D 单设置报告的 token 与判断时延不能外推视觉细节、人字与其他硬件。

### [LintSeq：合成编辑序列训练代码候选多样性](https://arxiv.org/html/2410.02749v1)

New #479。只作普通程序生成。§2.1–2.4 F2/3 保 linter 用于合法插入而非正确测试器；§3 小模型和动态样本 pass@k 等量对照，不能把样本覆盖换成墙钟或实际 repo 修复。

### [Loong：渐进长度、损失再权和推理重编码](https://arxiv.org/html/2410.02757v1)

New #484。§§3.1–3.3/F2–4、§4。逐段从短至长训练、变化的 text/video/joint 目标和 token 重编码；较长演示需要有效测量和局部采样控制，不能从受测视频外推时序因果、无漂移或等费用。

### [VLM 表示探针：从被观察对象的局部抑制回归](https://arxiv.org/html/2410.02762v1)

New #488。§3.1–3.2/F2–3、§4 的有限正交化和 COCO2014/Hallucination 指标。内部 logit lens 分数与最终生成分开，错误定位和视觉隐含对象质量另验；限定正常视觉理解，不声称可移植全模型。

### [Vinoground：短视频的顺序反事实](https://arxiv.org/html/2410.02763v1)

New #489。§3.1–3.3/T1 与 §4.1–4.2，1000 原定配对、text/video 与 joint-group 量尺分别使用；模型、人工、单模态基线和生成负样本范围各有角色，低样本排序不代表长视频或全部时序。

### [DynamicIR v4：时间词面偏置的新增对照](https://arxiv.org/html/2305.18952v4)

Replacement #568。[v3](https://arxiv.org/html/2305.18952v3) → exact v4。原版本已测时间变化语料。v4 §4.1 与 Appendix A.4 加对时间表达词面重合的定点分析，同检索口径下比 Q_new 与 Q_initial，并在重新微调和评价中共同移除查询时间戳；词面优点随条件改变，不能据总体新语料 hit@5 单独归因为知识更新。T4 对 continual pretraining 的更新参数对照是独立角色；当前只收时钟捷径诊断，保原算法和索引更新两路径。

### [Latte v3：在潜状态混合中另加局部精确支路](https://arxiv.org/html/2402.17512v3)

Replacement #641。[v2](https://arxiv.org/html/2402.17512v2) → exact v3。v2 尚无 Latte Macchiato。v3 §2.3/F3 令 l=0 专供滑窗标准注意力、其余为 Causal Latte，RGLRU 变体先把近期信息给 token 编码。§4.1 T1 一步步增配，但不同组合并非全部同参；F4 为 100 次受测 forward，A.5 的 runtime 仍依 latent 状态规模与 kernel，不能推出长窗全任务质量或端到端恒加速。

### [BinaryDM v4：按去噪块位置限制 EBB](https://arxiv.org/html/2404.05662v4)

Replacement #668。[v3](https://arxiv.org/html/2404.05662v3) → exact v4。v3 已有 EBB 和精度基线。v4 App.题名 Ablation studies T7–8，LSUN-Bedrooms 256² 中首/尾各 6 块、中央 13 块或全部的实际取舍，与二值正则强度扫描分开。新 T5 测 LDM-4，不能用旧 LDM-8 表直接作同模型加速；证据局限所列骨干、采样和质量指标。

### [TURNIP v3：把单序列及半确定调度效应分开](https://arxiv.org/html/2405.16283v3)

Replacement #703。[v2](https://arxiv.org/html/2405.16283v2) → exact v3。v2 已有 4×P100 和 8×A100 的 prefill/LoRA 场景与 fixed execution 粗结论。v3 §8 F12/14 显式分别给单序列与部分固定调度的同系统度量，后者四配置平均差异 4.02%、6.45%、13.4%、14.5%，和 v2 提及的最大值口径不同。仍需已知静态 task graph；双机型 RAM/CPU 与模型负载的差异、总吞吐和自回归 decode 不由 TTFT 推导。

### [PyramidKV v3：把层预算的时间份额拆开](https://arxiv.org/html/2406.02069v3)

Replacement #714。[v2](https://arxiv.org/html/2406.02069v2) → exact v3。v2 已有注意力漏斗、layer budget 和长任务质量表。v3 Appendix G/H T6/7 新测特定提示／输出长度下 allocation、selection 和 inference time，补 Llama-3-8B 对 SnapKV、H2O、StreamingLLM 的比较。正文没有足以独立复刻所有 hardware/服务负载的时延条件，不能把小 allocation 数转成高并发端到端收益，或由压缩质量外推全历史恢复。

### [VideoPhy v2：增测 CogVideoX 和物理失败反例](https://arxiv.org/html/2406.03520v2)

Replacement #718。[v1](https://arxiv.org/html/2406.03520v1) → exact v2。v1 已有 benchmark 和答案量尺；v2 §5.1 T3、F4–5 增 CogVideoX-2B/5B 人评分布与材质／流体失效对照，5B 的语义、物理各自分数不同，二者同时满足 39.6%。评估器训练显式缺部分后发模型，局部人工成功率不能推任意物理模拟或训练数据因果；只作版本评价证据。

### [Speculative Sampling v2：补旧 GPU 的 GPU 计时对照](https://arxiv.org/html/2406.11016v2)

Replacement #728。[v1](https://arxiv.org/html/2406.11016v1) → exact v2。v1 已有 A100 和附录总体解码时间。v2 Results on RTX 2080 TI GPU 的 T4 明确 11GB 环境中 Qwen 摘要目标由 7B 换成 1.8B、draft 保 0.5B，不能把差别全归 GPU；A.5 T5 的每步时间分别读。Exact profiling 的目标分布边界与 sigmoid 近似的采样偏移不合并，无通用跨硬件倍数。

### [Preble v2：补相同调度法在新版 backend 上的对照](https://arxiv.org/html/2407.00023v2)

Replacement #765。[v1](https://arxiv.org/html/2407.00023v1) → exact v2。v1 已有 vLLM 与 SGLang、E² 和 data-parallel RR。v2 Appendix C F11–12 延伸到 SGLang v0.3＋FlashInfer 0.1.6 的 LooGLE/ToolBench，另有相同 Mistral7B v0.2 在双 GPU VideoQA 下的 vLLM 试验。两个 workload 与 baseline 的分配策略必须分开；不能由 prefix hit 或服务 p99 改善推出 scheduler/SLO 无条件适用。

### [INPO v3：补指令模型起点的后训练对照](https://arxiv.org/html/2407.00617v3)

Replacement #767。[v2](https://arxiv.org/html/2407.00617v2) → exact v3。v2 已有 Llama-3-8B 来源、KL 正则消融及非 BT 成对比较。v3 §5 T2 和 Appendix B T4–5 列加入 additional academic tasks 的表现与 Llama-3-8B-It 起点对照，仍约束各方法的比较信号、长度和答复习惯。更换起点的数据与调参不能一般化为游戏均衡保证；原 T2 KL 消融改编号不重收。

### [Lookback Lens v2：对照隐藏态和 Attention 输出](https://arxiv.org/html/2407.07071v2)

Replacement #779。[v1](https://arxiv.org/html/2407.07071v1) → exact v2。v1 已有按当前／上下文注意力比例检测。v2 Appendix D.2–D.3 T13/14 新对比一层、多层、全部隐藏态和 Attention 输出，并记训练的探针范围。任务和 GPT‑4o 标注只作局部代理；若输入域、层、上下文条件换掉不得以 AUC 当真实幻觉处理。

### [SORSA v4：把对角乘法融到低秩因子](https://arxiv.org/html/2409.00055v4)

Replacement #819。[v3](https://arxiv.org/html/2409.00055v3) → exact v4。[09-25 的 v2/v3 检查](../../09/25/README.md)保留旧正则反例；v4 Appendix A Eq.14/F4 实增用 Up 按列缩放吸收 diag(Sp)，在 H100 SXM4 与 M2 Pro 跑局部 PyTorch 计时，不能证明反向／整模型加速。Eq.8 和 Thm1 仍宣全局凸，固定 V 取 rank‑1 投影有 |u²−1|，两端 ±1 值零而中点值一，且端点不可微；拒收一般凸性及相应全局梯度结论，不用反例否定独立局部乘法测量。

## 5. 缺口与下一步

本窗终态保留项见 §2 与[来源侧记](../_sources/daily-20241005/SOURCE_NOTES.md)。对日期索引受阻的固定来源，只在取得目标日或明确覆盖该日的官方目录、实际发布版本或可读同期原件时定点重开。保持腾讯混元整源及明确停止的 OpenReview 身份。未取得的原件、身份或日期不用于正面证据、Books 或无遗漏断言。

Canvas 的公开 beta 宣布已落本窗。当前 RSS 声称时钟较早，具时官方公开点和原正文回放更晚。收到 10-03T16:00Z 前含同一技术段的可读原页或能解释 RSS 时钟的同期记录时，才定点重开作者正文的更早归属。Movie Gen 的作者完整 PDF 已实获；同日旧页面和 PDF 回放读字节各遇 429 后停止，只保其历史版本同一性界限。

原榜 R682 系作者正式撤回，R745 两版原 PDF 实获后完成比较。FAN 位于 New #440，另见同核心 ICLR 投稿身份，论坛 Browser Challenge 后停止；其公开时刻和两稿实质差额待可读的同期作者原件，本次保身份，见[论文侧记](../_sources/daily-20241005/PAPER_NOTES.md)。#389 CogVideo 首公开 10-04T16:05:45Z，属下一北京窗，已向该窗移交。

## 6. 复核

非作者 /root 已对首批候选与 11 个重要修订作准入校准。Ch14 的 SageAttention 写前／实际写后通过。唯一段在 PASA 与 Q/K/V layout 之间，源族 SF-2024-ARXIV-2410-02367，快照 08db1c437865… → 实盘 fc16c816e106…，index dc9001fb2957ab1a5970b1318def5aebfde7c8a7 原值。Ch24 Movie Gen 写前／实际写后通过，唯一段在 2610.32381 后与 CineLOG 之前，源族 SF-2024-META-MOVIE-GEN，快照 fc9ab14de4b2… → 实盘 65dbf0b7edd1…，index 253632229bdf4856c88ab1f7a4a1d5e14f3795c6 原值，既有 HarmoniCa 已在写前快照。两处原邻接和 worktree/index whitespace 均核对。

复核者：/root/weekly_projects（非作者，整日报复核）。

结论：通过

独立回读 Friday 原榜 927 条的位置与正本 56 个 arXiv 身份，结合首批校准复核 45 个 New（含两条已有家族的重要证据）和 11 个版差，另核 Canvas 的具时公开、Vertex 的日期级兼容资格，以及 Movie Gen 原技术 PDF 的分窗比较。LLaVA 的 10-03 作者 blob 含总 benchmark 与旧数据统计，两处受控实验由 exact v1 T3/T4 首以可核表格进入报告，旧总榜与 T3 的 61.9 属不同任务。定点纠正 TSMC 的 DeepSeek 标注冲突和 Movie Gen one-shot 对照范围，追回 Seed 的可读目录范围，隔离 N440 归属；抽核撤回、同核心排除及安全停点。实际 Ch14 的 SageAttention 段与独立随后写入的 Differential Transformer 段可分别追溯，Ch24 仅指定新增段，两个索引对象相同。§2／§5 保外部缺口及重开条件，本窗可执行工作已收口。
