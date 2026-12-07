# Daily Research — 2025-03-09

**规范：** V3
**窗口：** 2025-03-08 ～ 2025-03-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T12:00:12+08:00

## 1. 结论

本窗在实际核查范围内保留 2 个候选家族：1 项标准审阅完成，1 项因外部材料缺失终态保留。Gemini Embedding 实验版 API 让输出维度成为可按检索任务与索引预算选择的参数；榜单成绩不支持低维部署或端到端 RAG 性能结论。其准入、标准证据和 Ch76 已有覆盖均经独立复核通过。

MPAW 的具名公告日和现存稿证据边界已独立核对，但现存稿不能替代 03-08 首个公开版本，维持「受阻 / 暂缓」，不计为审阅完成。SSI-FM 扩展样本未新增已核窗内候选。日级独立复核已通过实际核查范围；未改 Books，也不以此宣称来源无遗漏。外部保留项与重开条件见 §5。

## 2. 来源覆盖

具体历史快照、查询及筛选见[作者发现记录](../_sources/daily-20250309/DISCOVERY.md)。本表的边界是项目主题的公开事件，不把当前首页、搜索无结果或宽榜条目数当成覆盖证明。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [历史 Research Index](https://web.archive.org/web/20250316130241/https://openai.com/research/index/) 的 03-10 下一项即 02-27；[API Changelog](https://developers.openai.com/api/docs/changelog) 在 03-03 与 03-11 间无条目。另核当日文档导航公告。 | 已检查 | 未发现窗内研究或机制发布；文档导航不入选。 |
| SRC-ANTHROPIC | [历史 Research](https://web.archive.org/web/20250310194539/https://www.anthropic.com/research) 是精选入口；跟到 [03-11 News 快照](https://web.archive.org/web/20250311095258/https://www.anthropic.com/news)，实际首批卡片 03-06 Console/OSTP，向下到 02-24 Sonnet 和 extended thinking。 | 已检查 | 所核入口无窗内主线研究或技术报告，不把 03-06 Console/政策说明移入。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 在 03-05 KiVA 和 03-10 TIPS 之间无目录项；[Gemini API 发行日志](https://ai.google.dev/gemini-api/docs/changelog#03-07-2025) 与带时区作者公告交叉确认实验版。 | 受阻 | 已确认 1 个发布；[Google Research Publications](https://research.google/pubs/) 只有年份可定位，尚未恢复带日级日期的主线结果。 |
| SRC-META-AI | [官方 Blog 第 5 页](https://ai.meta.com/blog?page=5) 已读 03-12 Smartly 至 03-06 DINOv2 病理应用及下一项 03-05，无 03-07/08 技术发布卡。 | 受阻 | [Research Publications](https://ai.meta.com/research/publications/) 返回空展示，未定位当期快照；不据 Blog 为论文索引归零。 |
| SRC-QWEN | [03-15 旧站快照](https://web.archive.org/web/20250315100738/https://qwenlm.github.io/) 的最新发布是 03-06 QwQ-32B；[官方站点主支日期历史](https://github.com/QwenLM/qwenlm.github.io/commits/main/?since=2025-03-05&until=2025-03-11) 交叉确认。START 是窗外的独立论文事件。 | 已检查 | 无窗内主线发布。 |
| SRC-DEEPSEEK | [API changelog](https://api-docs.deepseek.com/updates/) 在 03-24 V3-0324 与 01-20 R1 间无条目；[open-infra-index](https://github.com/deepseek-ai/open-infra-index) 的二月开源周与四月推理引擎披露为相邻工程发布栏目。 | 已检查 | 无窗内模型或具名工程发布；不逐个审普通提交。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 在 03-03 Muon 技术报告与 04-07 费用公告间无记录；[MoonshotAI](https://github.com/MoonshotAI) 的近窗主线项目侧核 Moonlight、MoBA 与 Kimi-VL。 | 已检查 | 所核官方发布入口未见窗内主线材料；不拿 Kimi-VL 后续项目创建时间当公开时间。 |
| SRC-TENCENT-HUNYUAN | 继承用户暂停；未访问，不以其他入口替代。 | 受阻 | 仅在用户解除暂停后定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 初页停于 2025-12；[Release Notes](https://docs.z.ai/release-notes/new-released) 偏近期；[CogView4 项目更新](https://github.com/zai-org/CogView4#project-updates) 在 03-04 和 03-24 之间无发布。 | 受阻 | GLM 等其他相关历史目录未恢复；不能扩大 CogView4 的结论。 |
| SRC-BYTEDANCE-SEED | [历史 Research / 论文目录](https://web.archive.org/web/20250427134132/https://seed.bytedance.com/en/research) 内嵌索引按日期从 Seedream 2.0（目录北京时间 03-10，原文 03-11）跨到 Babel Tower（目录北京时间 03-03）；触发 SCI-FM 条目定点核。 | 已检查 | 所核历史技术目录没有窗内条目；目录日期差异不影响两侧判定。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/zh/research/) 和 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)；百度原始通稿的 ERNIE 4.5/X1 是 03-16 发布，仓库的 4.5 开源批次在 06-30。 | 受阻 | 窗内老版博客没有历史日级目录可验；仅能关闭这两个版本的日期线索。 |
| SRC-XIAOMI-MIMO | [首份 MiMo 仓库初始化](https://github.com/XiaomiMiMo/MiMo/commit/13f6091d654e35e86c306d95a543751a1dce6218) 和 [官方 MiMo-7B-RL 模型元数据](https://huggingface.co/api/models/XiaomiMiMo/MiMo-7B-RL) 均在北京时间 2025-04-30。 | 不适用 | 目标窗早于该 MiMo 公布项目的首发批。 |
| SRC-MINIMAX | 查中英文技术博客、[Agent Tech Blog](https://code.minimax.io/docs/techblog)、[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01) 与 [03-07 中文 News 归档](https://web.archive.org/web/20250307185309/https://www.minimaxi.com/news)。 | 受阻 | 中文归档可读页面模板但无带日期的发布卡，且快照早于窗尾；未恢复同期视频、音频和语言模型的完整发布界限。 |
| SRC-ARXIV | 核 2025-01 版日程及当期 8 个分类的 `/new`，与 `cs.PF`、`cs.MA` 的 `/recent` 均见 Fri 7 Mar 批；后侧 `cs.OS`、`cs.PL` 归档到 Mon 10 Mar，未见窗口对应的公告批。未抓 Catchup。 | 已检查 | cs.OS/PL 未恢复紧贴窗口的前侧快照；结论来自统一公告时钟与实际可见页头，不作两分类的独立档案完整性保证。 |
| SRC-OPENREVIEW | 由 MPAW 触发定点查 SSI-FM；[官方录用目录](https://sites.google.com/berkeley.edu/selfimprovingfoundationmodels/accepted-papers)读至末项。扩展组 HEAL/RMBoost 有早稿，OpenRAG 的 arXiv 事件在窗外、workshop 公开日未定。Seed 的 SCI-FM 是另一会场。 | 受阻 | SSI-FM 批量日期/修订端要求验证，不重试；具名版本/日期边界见作者记录。SCI-FM 03-05 录用通知不是正文公开。 |
| SRC-DEEPEP | 由 DeepSeek 的开源周线索定点核[公开 release](https://github.com/deepseek-ai/DeepEP/releases)及原始开源周条目，不审普通 PR。 | 已检查 | 开源周首发在 2 月；发布页没有本窗版本。 |
| SRC-DEEPGEMM | 同一线索定点核[公开 release](https://github.com/deepseek-ai/DeepGEMM/releases)及原始开源周条目，发布页读到旧侧 v2.1.0。 | 已检查 | 开源周首发在 2 月，当前公开 release 列表没有本窗版本。 |
| 表外：[MTEB](https://huggingface.co/spaces/mteb/leaderboard) | Gemini Embedding 的当期评估协议；当前活榜不替 2025 榜，采用作者精确 v1 的小节和表格核对。 | 已检查 | 实验版的逐维检索收益、索引延迟/内存对照未由其公开评估给出。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [State-of-the-art text embedding via the Gemini API](https://developers.googleblog.com/en/gemini-embedding-text-model-now-available-gemini-api/) | 2025-03-08 | 实验版让同一托管编码器暴露可截短前缀，把向量维度和最长可编码输入变成显式索引设计参数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 检索表示](../../../../books/part-07-agent/76-rag.md#检索表示决定可表达的匹配而不只是索引速度)，独立初审通过 |
| [MPAW: Multi-Preference Alignment through Weak Model Collaboration for Efficient and Flexible LLM Decoding](https://openreview.net/forum?id=zMtCKA4APY) | 2025-03-08 | 用可重加权的多个专用小模型差分引导大模型解码，把偏好组合数与需训练的代理数分开；2 + 2 + 2 = 6 | 受阻 | 暂缓：准入和现存稿证据边界已独核；缺 03-08 精确公开稿或同核版本证明，不写 Ch20 |

## 4. 证据与知识整合

### [State-of-the-art text embedding via the Gemini API](https://developers.googleblog.com/en/gemini-embedding-text-model-now-available-gemini-api/)

[Gemini API 发行日志](https://ai.google.dev/gemini-api/docs/changelog#03-07-2025) 和工程博文均标 03-07（原文日期）。博文作者的[同次发布帖](https://x.com/OfficialLoganK/status/1898081742767919384) 原字段为 `2025-03-07T18:42:06.000Z`，即北京时间 03-08；取该次有时区依据的对外公告日，不声称查到了 API 在每个区域首次可调用的时刻。Gemini API 的 `gemini-embedding-exp-03-07` 与 Vertex AI 的 `text-embedding-large-exp-03-07` 是同一实验模型，不重复计数。

发布的改变是接口，不是发明 MRL。博文规格明确给出 8K 输入、约 3K 维输出和可截短前缀；后出的[作者报告 v1 §3.2](https://arxiv.org/html/2503.07891v1#S3.SS2) 给出 3,072 维和专门联合训练的 768、1,536 维前缀。二者共同支持同一 encoder 提供多个表示宽度，但不支持任意宽度质量相同。相同 dtype 和向量数下，768 维原始向量存储是 3,072 维的四分之一；这不计 ANN 图、元数据或额外索引，也不降低编码器自身计算成本。8K 是输入上限，不是长 chunk 必能有效检索的证明。

博文公布 MTEB Multilingual 的任务均分 68.32；[v1 §5.1–5.2 及表 2](https://arxiv.org/html/2503.07891v1#S5) 的同族后续证据列出 132 个该榜任务，并区分任务均分、任务类型均分和 Borda 排名；例如总体分较高不妨碍 bitext mining 有其他模型领先。表格是跨模型质量对照，不是固定语料、索引和编码器后只改维度的消融；不能把总收益归给 MRL，也不能外推出 ANN 查询 SLO。该实验 API 的服务硬件、精度、并发和延迟预算未披露；此处没有运行复现。

Books 比差：`AGENT-RAG` [Ch76 编码容量与索引验收](../../../../books/part-07-agent/76-rag.md#编码容量与读出路径改变后索引也要重新验收) 已明确普通 Matryoshka 允许多前缀消费，但短前缀不保证保留全部约束，低维体积优势须与任务召回分验。08 日公告给出这一论点在托管接口中的实例，不增加新机制或不受已有章节约束的结果。文档与查询的模型版本、宽度和归一化应保持一致，变更后另验目标语料召回与成本；不凭 API 路由相同或向量形状相同混用旧索引。不改 Books。

### [MPAW: Multi-Preference Alignment through Weak Model Collaboration for Efficient and Flexible LLM Decoding](https://openreview.net/forum?id=zMtCKA4APY)

OpenReview 论坛索引列 `Published: 08 Mar 2025` 和 `Last Modified: 23 Apr 2025`、读者 Everyone；以该官方日期粒度落表，不造具体时刻。以下是[目前可读的 SSI-FM 稿](https://openreview.net/attachment?id=zMtCKA4APY&name=pdf#page=3)的作者侧证据，不假定其与首个公开版本逐项相同。

§3.1–3.2、Alg. 1 与式 (10)/(12) 分出两条路径：序列级用大模型扩展 chunk、以目标权重聚合小模型的对齐前后对数概率差再重排 beam；同词表的 logits 路径把加权差分施加到每个待采样位置。KL 特例中归一项在同一请求的候选排序中是常数，不等于通用散度或有限 beam 可以精确恢复最优策略。相对于已有单代理及 MOD，异构余量主要在序列重排，不可因同族 logits 可以相加就宣称跨词表逐 token 可用。

§4 的对照实际是 Qwen2-7B 强模型与 Qwen2-0.5B 代码/数学代理的 logits 路径，评价 GSM8K-CoT 与 Codex@1。偏数学配置最高 70.58，对应代码格缺报；等权在数学 68.99，相对基础模型的 1.52 有改善，但代码 45.49 低于基础 46.31，也落后直接微调的 65.7，数学亦未到直接微调 72.02。不能据此称全面接近微调、权重响应单调或已证明双目标 Pareto 前沿。作者未给可证异构 chunk 分支的对照或配对的在线开销；代理训练、驻留、额外前向和候选评分均计费，硬件、精度、运行并发、SLO 未披露。

Books 比差候选为 `MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md)，不是将解码策略放进 RLHF 训练目标。Ch20 已覆盖小模型 logit 差校正不等价大模型重训，且需词表、prefix 和预算对齐；MPAW 可能增加跨词表的序列候选层和请求级权重组织，但当前比较只证同族 logits 的局部能力边界。独立复核确认现件的证据边界；首公开版本未恢复，本窗不采用、不写 Books，后续仅按 §5 定点重开。

## 5. 缺口与下一步

本窗没有未完成的可执行工作。以下是本窗终态保留项，不用于正面证据、Books 写入、无遗漏断言或性能及安全保证；新增必要原件时只定点重开受影响项。

- **机构覆盖缺口。** §2 的 Google Research、Meta/FAIR Publications、智谱 GLM、百度文心和 MiniMax 未恢复当期日级技术目录。现有年份筛选、现代页面、近窗个别原文和半窗快照均不能归零。仅当出现带发布日期、可覆盖本窗相关主题的机构目录、发布索引或历史快照时，重开相应机构的该段。arXiv `cs.OS`/`cs.PL` 未恢复紧贴窗口的前侧页头；只在可得同分类官方历史页头时补验该侧，不扩大到其他日期或类别。详见[发现记录](../_sources/daily-20250309/DISCOVERY.md#每日机构来源边界)。
- **MPAW 首公开版本。** 论坛已核落窗，现件仍不证首版。保留「受阻 / 暂缓」；仅在取得与[版本记录](https://openreview.net/revisions?id=zMtCKA4APY)对应的首个公开 PDF，或带可审计版本映射、能核定与首版同核的作者存档后，定点重开该候选的 §3–4：先核日期与版本，再比原文 §§3–4（含 Alg. 1 和 Table 1）、实际验证的解码分支及反例，最后才复核 Ch20 比差。不重试 OpenReview 验证。
- **SSI-FM 具名日期及版本缺口。** [SICA、Diversity Collapse、Backtracking、Think/Prune/Train](../_sources/daily-20250309/DISCOVERY.md#ssi-fm-正反样本与停止点)及 [OpenRAG](../_sources/daily-20250309/DISCOVERY.md#扩展组检索表示与偏好数据)缺可核的日级公开日期与精确正文。仅在取得具名论坛的公开日期和对应版本、或可核日期及同核关系的作者早稿时重开该事件；录用目录与后出稿不为 03-08 定日。HEAL、RMBoost 的早稿去重已完成，只在出现确属本窗的实质修订原证时重开。SSI-FM 批量日期仍未恢复；只在可用官方日级批次与具名材料有新增线索时补核相关条目。
- **混元继承用户暂停。** 此次不访问、不替代、不归零；仅在用户解除暂停后重开本窗该来源。

本窗之外：START 的 arXiv v1 是北京时间 03-07，v2 提交不等于 03-08 公开。Gemini Embedding 的完整报告 `2503.07891v1` 属后出的正文事件，此处只作为已具名 API 发布的定点辅助原证，不计作当日新论文。

## 6. 复核

复核者：本轮主协调（非报告作者）
结论：通过

[日级独立复核原件](../_sources/daily-20250309/INDEPENDENT.md#扩展样本与日级独立复核)核对当期 arXiv 日程与保存页头、OpenAI／DeepMind／Seed／Kimi 的代表性目录边界，检查 SSI-FM 录用全页标题并定点复核具名早稿、日期排除及设计反证；未把普通排除项抽查写作逐条全量核验。START 维持日期排除，HEAL、RMBoost 等已核早稿不重复收录。两项候选均逐项复核：Gemini 准入、标准证据及 Ch76 已有覆盖通过；MPAW 的日期与现件边界已核，未恢复首公开版本，继续受阻并暂缓 Ch20。没有 Books 改动。签收仅覆盖实际核查范围，§5 缺口不是证据或覆盖通过。
