# Daily Research — 2024-08-11

**规范：** V3
**窗口：** 2024-08-10 ～ 2024-08-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:06:31+08:00

## 1. 结论

Meta 当日发布的 Spectral Filters 修订稿把疑似次级 Attention Sink 的诊断从整个残差向量换到 Key 投影空间。这让候选位置可区分度更清楚，但不能替代真实 Query 注意力或干预，现有书稿已解释这一区别。Gemma Scope 也确认有实质版差，但晚版的对象修改时间不等于公开日，隔离该线索。arXiv 周六仍显示周五原榜。本窗保留 1 个已深入审阅的重要修订家族，不重复评分；另有 1 条日期受阻的修订，无 Books 修改。部分机构的当日档案未恢复。

## 2. 来源覆盖

实际入口、日期证据和停止点见[本日发现记录](../_sources/daily-20240811/DISCOVERY.md)。未扫描每周来源组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml)中 08-06 至 08-13 模型、API、评估公告。 | 已检查 | 邻近 System Card 与 SWE-bench Verified 均不落本窗。 |
| SRC-ANTHROPIC | [News](https://www.anthropic.com/news)与 [Research](https://www.anthropic.com/research)限目标日的模型、Agent 与解释性。 | 受阻 | 未恢复当日 Research 历史页；7 月解释性更新不是本窗。 |
| SRC-GOOGLE-AI | [DeepMind 旧 Blog](https://deepmind.google/blog/page/9/)、[Google Research 8 月目录](https://research.google/blog/2024/08/)、[Publications](https://research.google/pubs/)；定点核 Gemma Scope 两代可读报告。 | 受阻 | 已确认报告的实质差异；需要新版公开日期证据，见 §4–5。 |
| SRC-META-AI | [FAIR 第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13) 2024 年 8 月段；开 [当日作者正文页及直链 PDF](https://ai.meta.com/research/publications/spectral-filters-dark-signals-and-attention-sinks/)，与 2 月首稿对照。 | 已检查 | 有同族重要修订；日期是 Meta 公开记录，不是 ACL 会议或 CDN 文件时间。 |
| SRC-QWEN | [原 RSS](https://qwenlm.github.io/blog/index.xml)中 08-08 Qwen2-Math、08-09 Qwen2-Audio 前后。 | 已检查 | 两个具名发布均在窗外。 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/updates/#date-2024-08-02)与[作者仓](https://github.com/deepseek-ai)限相关缓存和服务机制，08-02 至后续版本。 | 已检查 | 08-02 缓存发布不在窗内。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog) 07-31 到 08-28 段、[作者仓](https://github.com/MoonshotAI)按长上下文、推理、Agent 限当日。 | 已检查 | 日志和具名项目不能替代全部旧研究档。 |
| SRC-TENCENT-HUNYUAN | 用户暂停官方入口与不可分割材料。 | 受阻 | 等用户解除暂停。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4](https://github.com/zai-org/GLM-4)、[CogVideo](https://github.com/zai-org/CogVideo)按 08-10 原始发布日期和版本。 | 受阻 | 具名条目可查，08-10 全 Research 截面未恢复。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)英 0/20/40 与中文对应；[技术博客](https://seed.bytedance.com/en/research)英 0/20、中 0/20/40。 | 受阻 | 旧年英论文可见 47/52，中文空；博客未恢复当日页。 |
| SRC-BAIDU-ERNIE | [研究 Blog](https://ernie.baidu.com/blog/zh/)与[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2024 年 8 月、模型训练和服务机制。 | 受阻 | 当日研究原档未回收，现存服务日志非替代。 |
| SRC-XIAOMI-MIMO | [首代作者仓](https://github.com/XiaomiMiMo/MiMo) 2025 年创建记录。 | 不适用 | 尚未成为历史日源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[作者仓](https://github.com/MiniMax-AI)按 08-10 模型、长上下文、推理、Agent。 | 受阻 | 当日技术目录未恢复。 |
| SRC-ARXIV | [本窗 CS 原回放](https://web.archive.org/web/20240809160548id_/https://arxiv.org/list/cs/new)条目表仍标 08-09，三段分别 294/43/241，与周五 digest 相同；当日登记为 0。 | 已检查 | 周五计数不作本日新稿，也不排除独立机构发布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Spectral Filters, Dark Signals, and Attention Sinks](https://ai.meta.com/research/publications/spectral-filters-dark-signals-and-attention-sinks/) | 2024-08-10 | 重要修订：以投影后的 Key 相似和分规模旁证重新检验疑似次级 sink；不重复评分 | 深入完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14](../../../../books/part-02-model/14-self-attention.md#sink-与-outlier-需要跨-token跨深度共同诊断) 已区分大激活、注意力质量与机制归因 |

## 4. 证据与知识整合

### [Spectral Filters, Dark Signals, and Attention Sinks](https://ai.meta.com/research/publications/spectral-filters-dark-signals-and-attention-sinks/)

[2 月 arXiv v1 §7](https://arxiv.org/abs/2402.09221v1)已有 FFN spectral filters、dark signals 和 residual cosine 诊断，还不能判定高均值、低方差的注意力条纹是否是额外的 sink。08-10 的 Meta 作者页直接提供 camera-ready 原稿；其 §7/Eq. (5)/Fig. 15 改为观察投影后 Key 与首 token Key 的点积，在所测 LLaMA2-13B 上随深度更能区分候选位置与一般位置；App. F/Fig. 22 给出 7B 和 70B 的不同曲线。[ACL 正式稿](https://aclanthology.org/2024.acl-long.263/)的关键段和图相同，排版不同。点积仍受 Key 范数、样本和阈值选择影响，不能替代实际 Query×Key、Value 聚合或必要性干预；不据此保留/删除 KV。Ch14 已要求跨 token/深度、真实读写与反事实分别验收，故不再改书。采用的是本窗可核的作者重要修订事件，不重报 2 月首发，也不由会议周或 CDN 日期推断绝对首次公开。

### 非候选日期核对

[Gemma Scope 早版 20 页原件](https://web.archive.org/web/20240731171006id_/https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)与[晚版 26 页原件](https://web.archive.org/web/20240821070815id_/https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)是不同的对象。晚版 §4.5/Fig. 8 与 Figs. 19–23 新增指令调优模型上的字典迁移检查，App. B/Fig. 11 增加 transcoder 的评价分支。此处只用版本比较确认可能的重要修订，未把实验结论当本窗证据。早版对象时间 07-31 23:52、已知公开回放 08-01 01:10，跨两个北京时间自然日；07-31 作者资产发布有独立证据，仍保原归属。晚版稿面日期为 08-09，原响应 Last-Modified 为北京时间 08-10 00:17，最早取回该对象的公开回放为 08-21，这些日期不能互换；08-12 的 arXiv 公告也是另一事件。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言：

- Anthropic、Z.ai、Seed、ERNIE、MiniMax 的 08-10 日档按 §2 记录。取得可恢复当日的官方档案、缺页或具名日期正文时，只重开相应来源及家族。
- Gemma Scope 晚版修订有可读的精确原件，缺的是相同对象或同核心正文在 08-10 公开的日期依据。接受当天带时间/日期的作者发布记录、保存了相同对象代号或内容的公开原始回放，或其他足以把公开范围限定在同一北京时间自然日的证据；只重开该家族。本窗不评分、不采用实验结论。若获得早版公开日期证据，仅按实际归属日定点核验，不移动已确认的 07-31 资产发布。
- 用户暂停的混元及不可分割材料、指定 OpenReview 条目与替代路径不处理，解除授权才定点重开。AI for Science 不在当前范围。

## 6. 复核

复核者：`/root/aug11_review`（独立上下文，非日报作者）。
结论：通过

独立核 14 个来源的主题和停止边界，重取周六原榜、CDX 和当日 DataCite，分层抽核机构日期及历史缺页，未宣称复现各站全量历史分页。重新打开 Meta 2 月原稿、08-10 作者页所连 17 页原件及 ACL 正式稿；发现首稿摘要相似掩盖了 Key 空间诊断的实质修订，已纳入而不重评分，核对 Ch14 实际覆盖。独立取回两代 Gemma Scope PDF，核对对象代号、页数、散列和新增实验，修正为「有实质版差，缺当日公开日期」，不采用受阻线索。未写 Books；V3 校验与 Markdown/空白检查通过，不代语义验收。
