# 04-06 Daily：独立准入与日级复核

2026-12-02，北京时间。复核者：主会话（本日作者 Feynman，未由主会话撰写）。本次只审本日窗口及直接决定归属的相邻证据。

## 窗口与来源

- `2025-04-05` 北京自然日对应 `04-04 16:00Z` 至 `04-05 16:00Z`，右端不包含。我打开了 [2025-01-06 版 arXiv 日程原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)；当期美国东部为夏令时，常规公告在北京时间 04-04、04-07 的 08:00 夹窗。本窗没有应扫的常规公告榜；不拿提交日、邻窗或 Catchup 凑候选，不把这项观察推广到其他公开渠道。
- 作者原稿里的 OpenAI Research 缺口有可用恢复路径。我实际取回 [04-13 Research Index 的 HTML](https://web.archive.org/web/20250413005102id_/https://openai.com/research/index/)（解压 241,270 bytes），解析 9 张实际卡片：前两张是 [04-10 BrowseComp](https://openai.com/index/browsecomp/) 和 [04-02 PaperBench](https://openai.com/index/paperbench/)，其余只见 3 月或更早。PaperBench 04-04 的图像素材 `updatedAt` 不构成正文修订。恢复只覆盖历史索引实际可见切片；与 News RSS 独立，不是全站零遗漏证明。
- 核对来源表 14 项日源及两项定点触发。独立重新打开 Google [4 月 Blog 目录](https://research.google/blog/2025/04/)（04-03、04-08 夹窗）、Qwen [第二页](https://qwenlm.github.io/blog/page/2/)及[第三页](https://qwenlm.github.io/blog/page/3/)（04-29、03-28 夹窗）、[DeepSeek 发布日志](https://api-docs.deepseek.com/updates/#date-2025-03-24)（03-24、05-28 夹窗），另对 Google/DeepMind 与 Seed 定点补检，未得到可绑定本窗的新原件。其余独立核作者入口、页界和停止理由，不重扫目录或将发布日志解释为全部论文库。智谱、百度和 MiniMax 保留未恢复的当期技术目录；混元保持用户暂停，这四项均不是零命中。

## 重要归属与代表性排除

- **Meta 一个具名家族，保留首发不确定，交下一日具名检查。** [西语公告](https://about.fb.com/ltam/news/2025/04/la-coleccion-de-modelos-llama-4-el-inicio-de-una-nueva-era-de-innovacion-multimodal-nativa-para-inteligencia-artificial/)与英文是同次发布，另有 [日语官文](https://about.fb.com/ja/news/2025/04/llama-4-multimodal-intelligence/)回顾美国日期 04-05、未给小时；该美国日跨两个北京日。[AI at Meta LinkedIn 原帖](https://www.linkedin.com/posts/aiatmeta_today-is-the-start-of-a-new-era-of-natively-activity-7314365947975217152-bDKM)原始 HTML `SocialMediaPosting.datePublished=2025-04-05T19:18:56.322Z`，作者为 AI at Meta、正文给出 Scout/Maverick 架构与原公告链接；这是一个已定为北京 04-06 的同族官发，交日报 04-07 定点处理，不能倒推英文原页以前未公开。英文 18:51:32Z 存档也只给已公开的上限。HF 配套说明可见日期与索引模板只给日，仓建档不证明权重开放；不绕过 gated 下载。vLLM 正式 release/PyPI 与 NVIDIA 参与方文章是独立的窗外实现/报道事件，不代 Meta 的首次公开时钟，也不把 Behemoth 预告当已发产物。
- **两个当窗工程提案均打开了原 PR。** [#12772 MLA](https://github.com/ggml-org/llama.cpp/pull/12772)直接指回 #12725 解释分开 `attn_k_b_trans` 和 `attn_v_b`；新正文仍在重做量化与验证，后未合入，没有足以替换前案设计判断的证据。 [#12767 DP4A](https://github.com/ggml-org/llama.cpp/pull/12767)确有多卡对比，但原文是既有 Vulkan int-dot 路径的重调参，RTX 3090 不见提升，AMD/Intel 的结果也限所测矩阵和后端；合入 `04-05 16:04:04Z` 已过本窗。PR 引用的 [#12722 正确性修复](https://github.com/ggml-org/llama.cpp/pull/12722)是较早、独立的 quant dm 缓冲溢出导致 NaN 问题，已交 04-04 日报作者定点核查，不把这个结论算成 #12767 的新机制。不以未合入本身作为排除 RFC 的理由。
- **一个当窗服务排除。** [OpenAI Vision 状态原件](https://status.openai.com/incidents/01JR2HY5QDQ2Z0J0K54WCPFTFG)的 08:44Z 至 09:54Z 更新说明受影响人群、回落及恢复，没有公开原因或可比较设计；承诺后续 RCA 不支持现时推断。该原件不进候选，若有同窗正式根因稿才重开。

共核全部一项具名首发不明且具实质贡献的家族、当窗明确排除三项（工程提案二、服务公告一）、最近的正确性前置一项，以及可读的实际目录分层样本，不把其他机构的宽目录称作全文复核。确定且符合准入的候选为 0，没有证据或 Books 写入待验。OpenAI 的来源处置修正、Meta 后日交接和 PR 限定需同步报告；同步并机械验证后可按隔离边界结案。
