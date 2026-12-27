# 2025-08-03 来源与筛选记录

窗口：2025-08-02 BJT。执行：2026-11-15 01:44～01:53 +08:00（后续追加独立记录）。本文件只记录本日实际发现与停止域，不继承其他日报或旧 Weekly。

## 1. arXiv 公告边界

- [2025-01-06 官方文档固定提交](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，[raw原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，实际保存在 [arxiv-availability-20250106.md](arxiv-availability-20250106.md)。网页缓存失败后 curl raw 成功，原文完整自读。
- 原文 schedule 为美国东部周日至周四20:00公告，周五/周六无公告；覆盖新稿、replacements、withdrawal notices、cross listings、journal reference。2025-08-02北京时间是2025-08-01 12:00 EDT至2025-08-02 12:00 EDT，其间无计划公告点。相邻计划点为Jul31周四20:00 EDT（Aug01 BJT）与Aug03周日20:00 EDT（Aug04 BJT）。这是日程推断，不是每篇实际公开证据。
- 主题边界预设：CL/LG 的language/foundation/reasoning model、Transformer/MoE、training/optimization/post-training；DC/AR/PL/OS/PF 的GPU/accelerator/kernel/compiler/collective/serving/KV/scheduling；AI/IR/MA 的LLM agent/tool/planning/RAG/memory；CV/RO 的multimodal/generative/world/action model/VLA。无当窗常规列表，不造跨周 catchup 或整月队列。
- 直接月列表试读 <https://arxiv.org/list/cs.CL/2508?show=2000> 返回404，未将其当空批次。高级检索试读（`language model`、date range=2025-08-02、announcement字段）实际返回表单 `Not a valid choice` 且提示公告只支持年月粒度，[原始响应](arxiv-date-search.html)；不能视为空结果，更不在月列表中逐篇造日归属。
- 辅助精确查询 `site:arxiv.org "2025-08-02" "language model"`、`site:arxiv.org "Sat, 2 Aug 2025" transformer` 返回无结果，仅为异常/早稿线索补检，不证明全源召回。
- 已知相关正控来自本日实际取得的机构目录：GSPO Jul27、Kimi K2 Jul11、Seed-Prover Jul31、Seed Diffusion Aug04、Deep Think Aug01。其作用是检验入口能找到真实相关发布及窗口边界，不复跑这些窗外家族，不把提交日或ID月份当公告。

## 2. 机构入口、实际发现与停止

| ID | 实际入口与本地原件 | 已读日期段/停止点与处置 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[Research Index](https://openai.com/research/index/)、[RSS](https://openai.com/news/rss.xml)；[RSS原件](openai-rss.xml) | Research首页并非历史段；RSS XML实际解析1387 item，覆盖2015～2026，仅提取目标邻近日期。Aug01 `Figma uses AI to transform digital design` → Aug04 `What we're optimizing ChatGPT for`，无Aug02 item。1387只是feed目录规模，不称本窗命中；`openai-index.html`来自尝试/news/research/，不是成功历史目录依据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)；[初始响应](../../../07/05/_sources/source-anthropic.html)、[真实分页观察](BROWSER_OBSERVATIONS_20261115.md#anthropic) | 五次See more实际越过目标日；Aug01 persona vectors→Aug09 cyber competitions，无Aug02卡片；止144卡Apr03，不作Methods队列。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Blog page6](https://deepmind.google/blog/page/6/)、[Google Pubs](https://research.google/pubs/)、[2025/08 Blog](https://research.google/blog/2025/08/)；[page6](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/deepmind-page6.html)、[Pubs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/google-pubs.html)、[月Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/google-blog-202508.html) | DeepMind page6 Jul/Aug段：Aug01 Deep Think→Aug05 Genie3（具体原页核验续记）；Google月Blog10条导航中Aug01 MLE-STAR→Aug06两项，未见Aug02。Pubs默认年级/主题目录不证明日级完整性，目标日未恢复片另记；不全扫681篇。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[Publications](https://ai.meta.com/research/publications/)、[Blog](https://ai.meta.com/blog/)；[原始响应](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/meta-research.html)、[浏览器观察](BROWSER_OBSERVATIONS_20261115.md#meta) | Research当前展示页成功，但不含目标历史段；Publications历史页恢复续记。搜索结果出现2026页面仅作噪声，未视为Aug02材料。 |
| SRC-QWEN | [官方旧Blog](https://qwenlm.github.io/)；[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/qwen-index.html) | 目录直接覆盖Jul27 GSPO→Aug04 Qwen-Image，无Aug02条目；止首页，不翻更早页。迁站横幅不等于历史内容不可得。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[官方Changelog](https://api-docs.deepseek.com/updates/)；[官网](../../02/_sources/deepseek.html)、[changelog](../../../07/_sources/daily-20250707/deepseek-updates.html) | 官方日期索引May28 R1→Aug21 V3.1，无Aug02模型更新；仅用目录，不采用2026变化或作者性能数字。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)、[Kimi-K2](https://github.com/MoonshotAI/Kimi-K2)；[Blog原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/kimi-blog.html) | 完整Blog26条：Aug01 Turbo→Aug22提速，窗口无条目。K2原仓库仅确认相关研究入口，不把当前README当Aug02历史release。 |
| SRC-TENCENT-HUNYUAN | [Research](https://hunyuan.tencent.com/research)、[HunyuanWorld-1.0](https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0)；[壳](../../../07/05/_sources/source-hunyuan.html)、[README](hunyuan-world-readme.md)、[UI](BROWSER_OBSERVATIONS_20261115.md#腾讯混元) | 真实全部列表止Feb03 2026；正控World1.0 README News/模型表有Jul26旧发布，不是Aug02新增，当前额外cache/量化段不能回填历史。2025历史目录片缺失，有限官方替代恢复续记。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方release](https://docs.z.ai/release-notes/new-released)、[GLM4.5官方Blog](https://z.ai/blog/glm-4.5)；[目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/zai-research.html)、[release](zai-release.html)、[UI](BROWSER_OBSERVATIONS_20261115.md#智谱) | 查看更多实到没有更多，止Dec08 2025；GLM4.5 Blog网页无可读行，未写不存在。有限旧官方恢复续记。 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research)、[Papers](https://seed.bytedance.com/en/public_papers)；[Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/seed-research.html)、[初始Papers](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/seed-papers.html)、[2025筛选UI](BROWSER_OBSERVATIONS_20261115.md#bytedance-seed) | Year2025 Page1/5直接跨目标：Jul31 Seed-Prover→Aug04 Seed Diffusion；无Aug02项。94为全年导航总量，未作题摘/证据队列；Blog历史片续记。 |
| SRC-BAIDU-ERNIE | [旧Blog](https://ernie.baidu.com/blog/zh/)、跳转[Research](https://ernie.baidu.com/research/)；[旧入口](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/ernie-blog.html)、[Research](../../../07/05/_sources/source-ernie.html) | 当前旧Blog已改主页；Research原件含Jun30 ERNIE4.5开源→Aug14 FastDeploy2.0，未见Aug02项。仅目录日期核查，不处理其窗外论文/工程内容。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/)；[原件](../../02/_sources/mimo.html) | Paper日期Jun04 MiMo-VL→Sep19 MiMo-Audio，无Aug02论文；当前Blog只显15条无日期，More入口恢复续记，不拿Paper覆盖代替Blog。 |
| SRC-MINIMAX | [EN Blog](https://www.minimax.io/blog)、[中文Blog](https://www.minimaxi.com/blog)、[Agent TechBlog](https://agent.minimax.io/docs/techblog)；[EN](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/minimax-blog.html)、[CN](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/minimax-cn-blog.html)、[Agent](../../../07/05/_sources/source-minimax-agent.html) | 中文当前目录Jan15 MiniMax01→Oct27 M2，中间无项但已知M1公开因此不能声称历史完整；Agent重定向当前Code research仅Sep19～Nov05 2026，不证明2025旧Agent段。官方旧研究定点恢复续记。 |

## 3. 辅助搜索的精确查询与权限

每条只读工具返回结果页；无自动翻页，不对无关命中建队列。搜索只发现/恢复，不授覆盖证明。

- 第一批：`site:openai.com/index "August 2, 2025"`；`site:anthropic.com "Aug 2, 2025" OR "August 2, 2025"`；`site:deepmind.google "August 2, 2025" OR "2 August 2025"`；`site:research.google "August 2, 2025" OR "2025-08-02"`。首批结果混入community.openai.com用户帖子和2024法律文章提及2025生效日，均非原始研究事件，不采用、不按Aug02评分。
- 第二批：`site:anthropic.com/research after:2025-08-01 before:2025-08-04`；`site:deepmind.google/discover/blog after:2025-08-01 before:2025-08-04`；`site:research.google/blog after:2025-08-01 before:2025-08-04`；`site:ai.meta.com/blog after:2025-08-01 before:2025-08-04`。结果多为当前目录/2026材料，日期过滤不可靠；已转原目录定位，未把空或宽结果当“无新研究”。
- 第三批：`site:qwenlm.github.io "2025" "August 2"`；`site:deepseek.com "2025/08/02" OR "2025-08-02" OR "2025/08/01"`；`site:platform.kimi.com/blog "2025年08月02日"`；`site:hunyuan.tencent.com "2025-08-02" OR "2025.08.02" OR "2025/08/02"`。仅Kimi完整原目录返回可用；其余无目标原始事件。
- 第四批：`site:zhipuai.cn "2025-08-02" OR "2025/08/02" OR "2025年8月2日"`；`site:seed.bytedance.com "2025-08-02" OR "Aug 2, 2025" OR "2025年8月2日"`；`site:ernie.baidu.com "2025-08-02" OR "2025/08/02"`；`site:mimo.xiaomi.com "2025-08-02" OR "2025/08/02"`。均无结果，仅辅助检索，无覆盖保证。
- 第五批：`site:minimax.io "2025-08-02" OR "August 2, 2025"`；`site:minimaxi.com "2025-08-02" OR "2025年8月2日"`；上节两条arXiv精确日期查询。均无结果，不作为零候选的单独依据。

## 4. 已发现窗外材料的停止判断

| 材料 | 本日原始日期依据 | 本日处置 |
| --- | --- | --- |
| [Try Deep Think in the Gemini app](https://blog.google/products/gemini/gemini-2-5-deep-think/) | 官方页面Aug01，已读完整核心；parallel thinking/延长推理/RL说明及局限均可见 | 相关但窗外，不评分/不采用；不为本日复跑Aug01，不声称该日已处理。 |
| [Persona vectors](https://www.anthropic.com/research/persona-vectors) | 本日真实Research目录及[原页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/persona-vectors.html)均为Aug01 | 作为日期边界正控，不搬到Aug02，不把后来arXiv登记当本窗首公开。 |
| [MLE-STAR](https://research.google/blog/mle-star-a-state-of-the-art-machine-learning-engineering-agent/) | Google Research 2025/08原目录Aug01 | 日期导航排除，不展开全文。 |
| [HunyuanWorld1.0](https://github.com/Tencent-Hunyuan/HunyuanWorld-1.0) | 当前官方README模型表Jul26；News原文定点读取 | 窗前正控；不采用当前代码块回填历史事件。 |
| Qwen GSPO / Qwen-Image | 本日原目录Jul27 / Aug04 | 窗外边界，不重新打开证据域。 |
| Kimi K2 Turbo | 本日完整目录Aug01 | 窗外边界，不当本窗加速论文。 |
| Seed-Prover / Seed Diffusion | 本日2025 UI Jul31 / Aug04 | 窗外边界，不创建Methods队列。 |

## 5. 后续实际恢复与最终停止域

执行：2026-11-15 02:14～02:19 +08:00。本节替代上文的“续记”待办状态，保留前面真实尝试历史；没有未做完的普通扫描或Methods待办转成外部hold。

### arXiv 错误入口已修复，相关标题仅有界导航

- sole 指出年月路径错误后，实际取得 [正确官方月页](https://arxiv.org/list/cs.CL/2025-08?show=2000)，[原件](arxiv-cl-202508.html)。1754是整月目录总量，不是本窗命中或逐项队列。只看月首前9个完整标题用于日期/主题正控；另看末端5项确认取得的是月导航而非单日。没有声称全1754题摘/贡献筛选完成。
- 月首相关标题包括 `PhysicsEval: Inference-Time Techniques to Improve the Reasoning Proficiency of Large Language Models on Physics Problems`、`FACTORY: A Challenging Human-Verified Prompt Set for Long-Form Factuality`、`Comparison of Large Language Models for Deployment Requirements`；同时可见词汇多样性/文化建模/省略消解/表格综述/embedding压缩等标题，仅作导航，不把主线不明者变为Methods请求。
- 对前两项实际取得完整题摘、当前官方页面及精确v1原件。它们可能相关，但本日只需处理公告日正控，不以主题相关倒推入选。没有把PhysicsEval物理题评价机械判为范围外，也没有采用其多Agent效果主张。

| 身份 | 精确v1原字段 | DataCite同DOI原字段 | 有限联合结论 |
| --- | --- | --- | --- |
| [2508.00079v1](https://arxiv.org/abs/2508.00079v1)，[v1原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/arxiv-2508.00079v1.html)，[当前页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/arxiv-2508.00079.html)，[DataCite](datacite-2508.00079.json) | 唯一v1：`Thu, 31 Jul 2025 18:12:51 UTC`；当前页另有Nov05 v2，不将它冒充v1逐字内容 | `doi=10.48550/arxiv.2508.00079`；`relationships.client.data.id=arxiv.content`；`state=findable`；`created=2025-08-04T01:20:58.000Z`；`registered=2025-08-04T01:20:58.000Z` | v1为Thu14:12:51 EDT，超过Thu14:00；最早SunAug03 20:00EDT=Aug04 08:00BJT，最晚registered=Aug04 09:20:58BJT，全界Aug04，不入Aug02。 |
| [2508.00109v1](https://arxiv.org/abs/2508.00109v1)，[v1原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/arxiv-2508.00109v1.html)，[当前页](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/arxiv-2508.00109.html)，[DataCite](datacite-2508.00109.json) | 唯一v1：`Thu, 31 Jul 2025 19:00:11 UTC` | `doi=10.48550/arxiv.2508.00109`；`relationships.client.data.id=arxiv.content`；`state=findable`；`created=2025-08-04T01:21:41.000Z`；`registered=2025-08-04T01:21:42.000Z` | v1为Thu15:00:11 EDT；最早Aug04 08:00BJT，最晚Aug04 09:21:42BJT，全界Aug04，不入Aug02。created未代替registered。 |

- DataCite原始请求为 `https://api.datacite.org/dois/10.48550/arxiv.<ID>`，网页工具失败后同URL curl成功；字段经JSON parser读取，时区经zoneinfo复算。两例原件无相互矛盾；不把registered改名为实际公开时刻，也不证明全球首公开或实验结论。当前官方页未见撤回/纠错标记；PhysicsEval后续v2未作为本日重要修订或Methods工作。
- 另实际执行以下七组异常/早稿线索辅助查询，均以 `site:arxiv.org "2 Aug 2025"` 为前缀，后接：`("foundation model" OR "language models" OR "mixture of experts" OR "reinforcement learning")`；`("GPU" OR "collective" OR "distributed training" OR "parallelism")`；`("inference" OR "KV cache" OR "serving" OR "scheduling")`；`("kernel" OR "compiler" OR "accelerator" OR "quantization")`；`("multimodal" OR "diffusion" OR "world model" OR "vision-language-action")`；`("agent" OR "tool use" OR "retrieval augmented" OR "memory" OR "planning")`；`("evaluation" OR "reliability" OR "alignment" OR "training dynamics")`。各一次工具结果页均无结果，未翻页；只说明这些辅助查询未给出异常线索，不证明零论文。
- 2025 schedule对清单各分类共同生效，本窗无常规批次可按类别逐页扫；因此其余分类不制造不存在的日列表，不把七组预设主题冒称七类官方批次已全量逐项查完。不使用arXiv catchup，不扩Jul/Aug跨周候选队列。两具名正控已经用联合约束关闭，不留下批量日期未知。

### 机构片段恢复

- **Google**：本日 [Deep Think](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/deepthink.html) 原页Aug01、[Genie3](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/genie3.html)原页Aug05已实际核日精度；page6只供月导航。Google Research Pubs默认2025计数681，仅年级分类；辅助 `site:research.google/pubs/ "2025-08-02" (model OR transformer OR training)` 无结果，不能证明该日所有独立论文。Blog月档已恢复，不把Pubs未恢复片扩大成整个Google不可用。
- **Meta**：真实旧Publications页面显示内容不可用后，由本日 [Blog page3](https://ai.meta.com/blog/?page=3) 的实际 Publications 链接恢复到 [当前官方论文目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)，[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/meta-publications-current.html)。该目录首屏2026条目后混入2019/2020等非单调日期，无日/年过滤表单，只有Next；无限翻该宽目录不能证明Aug02完整，不扩Methods。Blog page3 [原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/meta-blog-page3.html) 已见Jul31 Upwork→Aug07 Biofy（另夹旧置顶），无Aug02卡片；只授这段Blog目录。辅助 `site:ai.meta.com "August 2, 2025" (model OR training OR inference OR agent)` 无结果，仅辅助。FACTORY原始论文身份本日已具名日期关闭，非Meta所有论文批量未知。
- **Hunyuan**：全部目录真实到尾但最早2026年，官方README News明确Jul26 World1.0首发/技术报告、Aug15量化版，均非本窗；当前cache/量化段不回填Aug02。辅助 `site:hunyuan.tencent.com "2025年8月2日" (模型 OR 论文 OR 推理)` 无结果。所缺仅2025-08-02机构历史研究日片，不是World1.0原件或所有源访问受阻。
- **Z.ai**：旧 Research 查看更多到底无2025年8月段；release原件最早Sep30。`z.ai/blog`返回404，但具体 `z.ai/blog/glm-4.5` 浏览器已成功恢复Jul28官方正文，见[UI记录](BROWSER_OBSERVATIONS_20261115.md#glm-45-官方旧blog)，[官方仓库README](glm45-readme.md)支持材料身份而不补造发布日期；目标历史目录日片仍缺。没有把具体Blog恢复失败当外部hold。
- **Seed**：从本日实际Research导航进入五类Blog，[Foundation](../../02/_sources/seed-blog-foundation.html)、[Visual](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/seed-blog-visual.html)、[Audio](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/seed-blog-audio.html)、[AI Infra](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/seed-blog-ai-infra.html)、[Frontier](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/seed-blog-frontier.html)原件已保存。各目录均跨目标且没有Aug02项：Foundation Jul31→Aug21；Visual Jun11→Sep09；Audio Jul24→Apr09 2026；AI Infra Mar10→Aug14；Frontier Jul22→Dec02。**Seed Diffusion Preview Blog为Jul31，而Papers事件为Aug04**，不可将后者说成家族全球first；本日不复跑窗外两事件。没有遗留“Blog首页太新”的泛缺口。
- **MiMo**：Paper目录成功；浏览器实际More展开至15 Blog项且变Show less，无日期且皆为当前系列/评估展示，不含目标历史日期索引。主站和日期辅助查询未恢复2025-08-02的Blog日片；不逐篇读无关2026博客来制造旧事件，也不把Paper段当整个Blog覆盖。
- **MiniMax**：EN/CN目录及旧Agent URL的当前重定向研究页均已实际处理；中文Jan15→Oct27跳跃不当完整历史。定点恢复 [M1官方仓库](https://github.com/MiniMax-AI/MiniMax-M1)、[README](minimax-m1-readme.md)、[作者原始论文](https://arxiv.org/abs/2506.13585)及[原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/08/_sources/daily-20250803/minimax-m1-abs.html)，说明真实旧研究仍可恢复、当前Blog并非全部历史；v1提交日不改名为首公开。`site:minimax.io "MiniMax-M1" "Jun" "2025"` 无结果，猜测news/minimax-m1入口超时不作为必要采用依据，未继续猜路径。缺口限定为Aug02旧Research/Agent日片，不声称M1正文受阻。
- M1仓库身份另实际请求 `https://api.github.com/repos/MiniMax-AI/MiniMax-M1`，[原始API响应](minimax-m1-repo.json)为同一公开仓库；`created_at`/`pushed_at`只是仓库元数据，不推断Aug02公开事件、历史可见性或论文日期，不继续遍历其commits/PR。此JSON为下载的primary原件，不是报告镜像或指纹账本。

### 本次源检查终点

确定当窗候选0；没有当窗已准入后因访问或工作量而删项，也没有尚可执行的Methods/Books差额。六处目标历史片（Google Pubs、Meta Publications、Hunyuan旧研究目录、Z.ai旧研究目录、MiMo旧Blog、MiniMax旧Research/Agent）已在有限原始入口/渲染/具体正控/日期辅助恢复后隔离；不得据它们宣称全渠道无遗漏或零事件。只有新的官方日级记录/存档/具名事件到达时，才定点重开对应日片。

每日来源14行均记录；未扫描每周组。没有候选引发按需源，因此按需未触发；对官方GitHub原件的定点恢复只是机构证据，不是全站/全release扫描。
