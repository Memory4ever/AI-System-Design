# Daily Research — 2024-12-22

**规范：** V3
**窗口：** 2024-12-21 ～ 2024-12-21
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T22:30:00+08:00

## 1. 结论

本窗收录 **1 个材料家族，完成标准审阅**：ARC Prize 在 o3 预览同场公布了限于当时模型和评估样本的两档推理预算结果。高预算档表现更好，不能把两档合成一个无预算标签的「o3 能力」；也不是公开了底层方法或通过安全评估。既有 Books 已解释相同原则，故不改书。当天无常规 arXiv 公告；前一北京自然日的 Deliberative Alignment 不重列。[原始依据与停止位置](../_sources/daily-20241222/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-20 → 12-27、[Day 12 首播](https://www.youtube.com/watch?v=SKBG1sqdyIU)（北京时间 12-21），并核[同期计划正文](https://openai.com/index/early-access-for-safety-testing/)和[配套研究](https://openai.com/index/deliberative-alignment/)。 | 已检查 | 预览、研究首公开、对外申请及后来的生产发布分开。 |
| SRC-ANTHROPIC | [12-21 原新闻回放](https://web.archive.org/web/20241221164515/https://www.anthropic.com/news)及[研究档](https://www.anthropic.com/research)，可见新闻的最新内嵌 `publishedOn` 为 12-18 Alignment Faking；[Agent 工程文](https://www.anthropic.com/research/building-effective-agents)标 12-19。 | 已检查 | 网页捕获时刻不当文章发布时刻；只覆盖可见研究/工程切片。 |
| SRC-GOOGLE-AI | [Google Research 十二月档](https://research.google/blog/2024/12/)、[DeepMind 论文选列](https://deepmind.google/research/publications/page/3/)。12-20 图算法博客链接的是[五月同核心理论与实验](https://arxiv.org/abs/2405.18512v1)，12-23 latent deliberation 为窗外目录项。 | 已检查 | 正式库挂载日不能重置论文首公开日。 |
| SRC-META-AI | [Publication 历史切片 p9](https://ai.meta.com/global_search/?page=9)、[p10](https://ai.meta.com/global_search/?page=10)与[官方博客 p13](https://ai.meta.com/blog/?page=13)，限开放模型架构、训练；可见日期从 12-18 跨到 2025-01-02。 | 已检查 | 不由相邻卡片断言未公开素材不存在。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml) QwQ `2024-11-28 +0800` → QVQ `2024-12-25 +0800`。 | 已检查 | 可见技术目录无本窗新项。 |
| SRC-DEEPSEEK | [官方更新史](https://api-docs.deepseek.com/updates/) V2.5-1210 → V3 12-26，模型/训练/推理查漏。 | 已检查 | 不将 V3 后出机制提前。 |
| SRC-MOONSHOT | [Kimi 平台更新史](https://platform.kimi.com/blog/posts/changelog)12-02 → 2025-01-13；原 [Kimi k1 公布](https://web.archive.org/web/20250906135434/https://mp.weixin.qq.com/s/8cip3dehL8OIfZSnbZ1ftQ)已在本窗前，补 [MoonshotAI 组织切片](https://api.github.com/search/repositories?q=org%3AMoonshotAI+created%3A2024-12-21..2024-12-22&per_page=20)。 | 已检查 | 建仓查询只作查漏，不当全机构发布证明。 |
| SRC-TENCENT-HUNYUAN | 依用户授权边界暂停整源及不可分材料，未查入口或替代来源。 | 受阻 | 仅恢复授权后定点重开。 |
| SRC-ZAI | 首查[研究](https://www.zhipuai.cn/zh/research)与[发布档](https://docs.z.ai/release-notes/new-released)；定位 [CogAgent 原权重仓历史](https://huggingface.co/zai-org/cogagent-9b-20241220/commits/main)与[官方说明](https://www.zhipuai.cn/zh/news/76)。 | 受阻 | 当日研究目录未恢复。仓名 `20241220` 与建仓字段不证明权重或正文当时已向所有人公开。 |
| SRC-BYTEDANCE-SEED | [2024 英文论文接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)最新目录日期 12-19，[英文博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)最新 12-12。 | 已检查 | 目录挂载日期仅作定位。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)和[千帆官方更新档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 2024 年段，12-19 → 12-26 夹窗。 | 已检查 | 只对现存公开技术切片。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)：MiMo 开源推理模型于 2025 年 4 月首发。 | 不适用 | 只对清单 MiMo 源。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)技术博客、[Agent Tech](https://agent.minimax.io/docs/techblog)与 [官方组织本日切片](https://api.github.com/search/repositories?q=org%3AMiniMax-AI+created%3A2024-12-21..2024-12-22)。 | 受阻 | 未恢复可覆盖本窗的正式历史目录或具名本日正文。 |
| SRC-ARXIV | [当年官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)与 [12-20 原榜](https://web.archive.org/web/20241220030524id_/https://arxiv.org/list/cs/new)、[12-23 原榜](https://web.archive.org/web/20241223030844id_/https://arxiv.org/list/cs/new)夹窗。 | 已检查 | 本日无普通批次，不适用于日间作者发布。 |
| SRC-OPENREVIEW | [NeurIPS 官方日程](https://neurips.cc/Conferences/2024/Dates)最晚当地 12-15；本日无已确认的新公开集会论文批次触发。 | 未触发 | 不常规扫描数据库；用户指定单项仍暂停。 |
| 表外：[ARC Prize 原评估](https://arcprize.org/blog/oai-o3-pub-breakthrough) | Day 12 的 o3 预览触发一次具名的评估协议与结果复核；评测方[同场发布记录](https://x.com/arcprize/status/1870169260850573333)可确定本窗。 | 已检查 | 测试协调方原件只支持所用评估条件和结果，不能支持训练细节、普遍推理能力或部署安全。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ARC Prize 的 o3 预览评估](https://arcprize.org/blog/oai-o3-pub-breakthrough) | 2024-12-21 | 在同一半私有题集下，改变每题样本预算会改变预览快照的得分；比较身份须绑定预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 完整评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)与采样预算 |

同场开放安全研究申请和 o3/o3-mini 预览不另计家族；没有完成的安全评价或架构正文支持额外的机制结论。

## 4. 证据与知识整合

### [ARC Prize 的 o3 预览评估](https://arcprize.org/blog/oai-o3-pub-breakthrough)

**归属。** 评测方账户[同场公布](https://x.com/arcprize/status/1870169260850573333)的原字段 `created_at=2024-12-20T18:07:52Z` 属北京 12-21；原技术文说明结果在 Day 12 展示。同日[公开评估提示版本](https://github.com/arcprizeorg/model_baseline/blob/4af6b3a0df1321c540e9302a732e883941388272/prompt_example_o3.md)是具名复查证据，不等于完整运行环境。

**证据与边界。** ARC Prize 作为测试协调方，按 OpenAI 指定的两个配置测试预览快照；在同一 100 条半私有评估题集上，每题 6 和 1,024 个样本的预算对应不同评估得分，高预算档更高。公开训练题与半私有测试题、模型身份与推理预算须分别记录。[同场公开部分的结果文件](https://github.com/arcprizeorg/model_baseline/commit/e1fc33ce4992bb89be04d19e30b3ea61594b58d3)不是半私有任务全集。材料没有独立重复运行或完整内部搜索／选择方法，不证明普遍的算力因果规律、私有训练数据状况、实际生产成本或安全。后来的价格更新不补当时运行条件。同场申请开放只有项目发布事实；不能把 ARC 结果当安全评估。

**Books 已有覆盖。** [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已经要求绑定 artifact、解码与预算，并在评估分布和污染部分限制外推；[Ch20](../../../../books/part-02-model/20-sampling.md#test-time-budget-是-runtime-policy不是免费能力)说明每请求预算、轨迹和候选选择不能合成同一控制量。本次只保留历史例证，不改 Books。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- **历史研究目录：** 智谱和 MiniMax 未恢复本窗官方相关发布的日期切片。只在取得 2024-12-21 的具名原文或能确立该日覆盖的回放后重开对应项。
- **暂停范围：** 腾讯混元整源及不可分材料和用户指定 OpenReview 单项未查询或寻替代入口，只在有明确恢复授权时重开；ROADMAP 暂缓的 AI for Science 不纳入。

## 6. 复核

复核者：`audit20241222`（独立、非作者）。

结论：通过

独立核两侧 arXiv 原公告与 EST 日程、OpenAI 官方直播/研究 RSS 和 CogAgent 原提交/公告；从首稿漏掉的同场具名评估补入 ARC Prize，核评测方发布字段、原技术文和实际 Books 论点。1 家族按标准审阅，不声称通用能力、安全、私有数据无污染或生产性能；修正 Markdown 候选表和发现记录的小节定位。未重扫每周来源或访问暂停材料。V3、链接及空白检查通过。
