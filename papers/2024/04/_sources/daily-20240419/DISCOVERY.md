# 2024-04-19 Daily：发现、日期与筛选原件索引

默认窗口 BJT `2024-04-18 ～ 2024-04-18`。检查于 2026-12-03 11:58～12:13 +0800。仅此窗 Daily；没有 Catchup、周源扫描或恢复暂停来源。[日报](../../19/README.md) 是候选、证据和 Books 判断入口。

## 可复查的公告与停止点

- 从 [arXiv CS 当天公告](https://web.archive.org/web/20240418013637id_/https://arxiv.org/list/cs/new) 还原原页，捕获 `20240418013637 UTC`，公告标题 `Thu, 18 Apr 2024`，原件 SHA-256 `12399653621fa0483cab1037c3f84c8d612feb8a0e5090a04f9d7f025d368231`。校验 `364 New / 39 Cross / 273 Replacement` 是聚合公告行数，不是目标主题命中或审阅数。`find-board.rb 2024-04-18` 取原件，再 `board-rows.rb <原件> [arXiv IDs]` 分组取题名/摘要。提交时刻只用于定位精确版本，4 月 18 日公告日决定本窗事件，不将 v1 的提交或目录索引日写成全球公开日期。
- 依 `cs.CL/LG/DC/AI` 查 foundation/LMM/LLM 的训练、压缩、ICL、prefill、serving、并行、可拒答评测与 Agent graph；`cs.CV/RO` 查 multimodal representation、diffusion、embodied planning、affordance、world models；`cs.AR/PL/OS/PF` 查 GPU/accelerator、weight coding、kernel、memory、server；`cs.IR/MA` 查 RAG/retrieval、prompt、协作和 memory。按标题和分类做有界补检，额外定点扫 Replacement 标题中 `GPU/CUDA/kernel/parallel/LM/retrieval/foundation/multimodal`，按 ID 去重，跨列命中只取一次。停止于三组结束，不因已恢复宽列表就读完整 CS 的 676 个条目。主题可能相关的读完整题摘，v1/vN 用 `abs` 提交历史、原文 HTML/PDF、纠错/撤回标记核对，非相关领域无需追加取证。
- 精确版本：New 中日报每个链接均为 `v1`；Replacement 对照为 `2301.04104v1→v2`、`2309.15098v1→v2`、`2311.09835v1→v2`、`2312.06722v1→v2`、`2312.07401v3→v4`、`2312.14972v2→v3`、`2402.11035v1→v2`、`2403.19708v1→v2`，只取影响证据判断的变化。AttentionStore 的 [首次正文日报](../../../04/02/README.md)仍有效，只修正本窗声明，不改旧候选日期。

## 机构入口与首公开辨识

- OpenAI 直接读 [RSS XML](https://openai.com/news/rss.xml) 的 April pubDate 条目，从发布时间过滤而非最上面一页；`The Instruction Hierarchy` RSS `2024-04-19 19:00 UTC`（BJT 4 月 20 日），不在本窗。Anthropic 检查 [研究](https://www.anthropic.com/research)、[主题索引](https://www.anthropic.com/news?subjects=alignment)，`April` 的 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024) 是 4 月 26 日，不以标题月份判断。
- Google 分开查 [DeepMind 8](https://deepmind.google/blog/page/8/)／[9](https://deepmind.google/blog/page/9/) 和 [Google Blog 的 2024 索引](https://research.google/blog/2024/)的 4 月范围。Google Research 相邻 April 17 `Robust speech recognition in AR through infinite virtual rooms with acoustic modeling`、April 19 `Improving Gboard language models via private federated analytics`。DeepMind [Many-Shot 作者目录](https://deepmind.google/research/publications/88349/)可见 `April 17` 和 `datePublished: 2024-04-17T00:00:00+00:00`，页面是摘要，正文唯一入口指向 `arxiv.org/abs/2404.11018`。没有早一日独立公开全文的证据；采用当日公告 v1 的正文事件。DreamerV3 不使用后来整理目录或 Nature 出版日期覆盖已知版本。
- Gboard `2404.11607` 由 Google Blog 相邻标题做有界补检：博客原文为 4 月 19 日，回查 4 月 18 日 CS 公告 New 行与[精确 v1 正文](https://arxiv.org/html/2404.11607v1)；原文页眉 4 月 17 日是提交日，不并入次日日报的后来博客或用 v2 结论替换。
- Meta 研究/Blog 4 月位置命中同日主公告和责任说明；配套当日 [模型卡 Git blob](https://github.com/meta-llama/llama3/blob/67a8d004beadbb449ed9786ed01dbc47a5f431fe/MODEL_CARD.md)的官方字段 `Model Release Date April 18, 2024` 与公告一致。Git commit authored time 是版本原件定位，不当作权重公开时刻。Hugging Face 合作方的[同期公开说明](https://huggingface.co/blog/llama3)也写 April 18，不把仓库创建或 staging 时间当可下载证明。归于模型、配套模型卡和防护说明一起公开的一次事件；4 月文章的待发更大型号不等 405B 可下载，7 月 [arXiv 技术报告](https://arxiv.org/abs/2407.21783)另属报告事件。
- Qwen 检查 [Blog 第 7 页](https://qwenlm.github.io/blog/page/7/)末段 4 月 25 日和[第 8 页](https://qwenlm.github.io/blog/page/8/)4 月 16 日，日期区间跨窗无新命中。DeepSeek/Moonshot/Z.ai/MiniMax 的 GitHub 组织定点检查 `org:{deepseek-ai,MoonshotAI,zai-org,MiniMax-AI} created:2024-04-18` 每查询 `total_count=0`、`incomplete_results=false`；只排除在该检索口径下创建的 repo，不能据此排除对旧 repo 的发布、转为公开或公告。配合官网 Blog/Research/发布说明，用机构名加日期和 `model/release/research` 检索，本窗未恢复足够历史切片；不以站点空结果计覆盖。MiniMax 相邻 abab 6.5 的 4 月 17 日同期转载仅作定位线索，未作为原始技术证据。
- Seed 使用 [paper](https://seed.bytedance.com/en/public_papers) 和 [research/blog](https://seed.bytedance.com/en/research)，从目录的公开查询按 `ArticleType=1/2`、2024 年、`page_token=0,20,40` 读取：论文 19/18/10 总 47/52，博客 2/0/0 总 2/31（20 页后已 `has_more=false`），`ArticleMeta.PublishDate` 转 BJT 后可见论文从 1 月 19 日至 12 月 19 日，无 4 月 16～20 日条目，博客仅 10 月 11 日、12 月 12 日；`total` 与返回差额保留。不能用 0 条证明当时未发布。Baidu 官方技术博客现版与 ERNIE 项目同题定点查找，没有还原全窗目录；MiMo 以小米季报的 2025 首次发布判断不适用。暂停腾讯不打开，不代补周源。
- AgentKit 的 [0.1.0 元数据](https://pypi.org/pypi/agentkit-llm/0.1.0/json)有 `2024-04-10T03:24:51.311046Z` 上传和动态 DAG 的项目描述，paper 链接为占位；[0.1.3 元数据](https://pypi.org/pypi/agentkit-llm/0.1.3/json)有 `2024-04-18T03:01:37.212993Z` 上传及本篇 arXiv 链接。前者已披露 compose、query、after-query 和依赖/改图；本窗只审查 2404.11483 的系统对照，artifact 不重复计候选家族，上传时间不作正文首公开时刻。

## 代表性未入选与轻量 revision 对照

下列不是全部公告，按主题、排除理由和来源分层供独立复核。安全类只记录身份、证据边界和防守用途，不保留攻击步骤。

| 来源/材料 | 处理及理由 |
| --- | --- |
| `2404.10779` 企业微调指南 | 读完整摘要：企业文档/代码数据加工及定性经验，缺少能归因到特定格式或在成本相同条件改变 RAG/微调选择的对照。 |
| `2404.10875` AI accelerator dataset | 读完整摘要：基于 Gemmini 模板提供语料，不是新的 kernel/资源或正确性机制；未报告可支持替换现有设计路径的对照。 |
| `2404.10981` RAG survey、`2404.11584` Agent architectures survey | 完整摘要提供分类、现状与设计话题，不是具体新故障、协议或评价口径；不因可映射 Ch76/81 入选。 |
| `2404.11086` ViLLM-Eval、`2404.11553` Language Ranker | 读题摘：特定语言评价套件、跨语种相关性。未隔离分词、训练语料/题型难度或 evaluator 效应，不用它改跨语言能力的设计判断。 |
| `2404.11120` TiNO-Edit | 已读摘要：局部图像编辑用时刻/噪声优化提高指定编辑稳定性，未支持独立于该编辑流程的新训练、通用生成或评价约束。与 `2404.11615` 显式改变逐步采样条件的主线对照分开。 |
| `2404.11459` Octopus v3 | 定点读精确 v1 §§3–4：图像接入继续沿用 v2 functional tokens；功能例和端侧适配声明不能建立模型 token 与外部授权、控制/失败恢复或等质量端到端收益的新增结论。 |
| `2404.11121` TransLinkGuard、`2404.11262` SaMIA | 读完整题摘后核防守/审计相关性：前者是边缘 TEE 的受限保护，摘要的等价黑盒并非端到端保证；后者属于文本输出上的隐私审计信号，不把统计代理当真实 membership。保留防守筛选入口，不复制攻击过程；如独审发现防守测量机制额外增量，只重开该项。 |
| `2404.11449` 临床对话领域应用、`2404.10841` 遥感/气体检测、`2305.15964` 疾病 CAD 修订 | 当前范围外的领域预测或模型应用，不从报告旁路恢复 AI for Science。 |
| `2311.12275v4` on-device personalization、`2312.03740v2` prompt survey | 精确前后版本有引用/表达调整，核心缓冲策略/实验族或综述内容未出现需重做判定的变化，不把 `Replacement` 本身列作新事件。 |
| `2403.09347v2` BurstAttention | v2 主要澄清 TP 和文字，重点核算法与对照；无需把此前分布式 attention 技术当本窗首次发布。 |
| `2403.00824v2` Information Flow Routes、`2404.02145v2` IL-CLIP | 对照 v1/v2：前者新组织 activation patching 和 route 附录说明，原算法与 attribution／因果区分保留；后者文字、引用和表展示变化，未找到新 benchmark 人口/机制。精确去重：[InfoFlow 初版](../../../03/06/README.md)、[IL-CLIP 初版](../../04/README.md)。 |
| `2404.05904v2` Hallucinations Leaderboard | 正文/图表的重点比较保留，所检差异在致谢经费，不能由版本标签重记为重要评估改变。 |
| `2404.04849v2` 安全相关替换 | 只核精确版本元数据、章节差异和防守口径；未见核心正文发生需要更新防守结论的变化。不能写攻击/绕过步骤，且不计为候选。 |

不承诺所有非主题标题都逐一检查，不把抽检作为全量验收。外部目录限制和独立复核在日报 §5–§6。
