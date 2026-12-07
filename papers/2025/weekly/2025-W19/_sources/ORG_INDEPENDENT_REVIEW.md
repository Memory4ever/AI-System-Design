# 2025-W19 机构来源与具名发布独立复核

复核者 `/root/weekly_org`。2026-12-02 10:21～10:26 +08:00，按北京时间 2025-05-04～05-10 复核 [W19 机构来源记录](WEEKLY_ORG.md) 的 16 项来源状态，并定点检查对应 Daily 的 Anthropic API 发布日期保留项。复核覆盖当期产品及接口决定、窗口相邻排除和复用范围；其余每日来源、论文、工程 release 与书稿改动不在本次复核范围。混元全源 Stop 继续适用，未打开该机构入口。

## 发布准入与日期

- **Mistral Medium 3 · 05-07 原厂日。** 公开 [News](https://mistral.ai/news/) 日期序列为 05-21 Devstral、两条 05-07、04-09 RAG Judge；[API 更新](https://docs.mistral.ai/resources/release-notes) 的 05-07 条目独立确认模型发布。读 [模型原文](https://mistral.ai/news/mistral-medium-3/) 的 Highlights、Top-tier performance、Built for enterprise use cases 与 Available today。La Plateforme、SageMaker 和至少四张 GPU 的自托管条件是厂商可用性声明。其余 provider 仍为随后计划。价格、第三方已报告分数与自测结果不能跨部署归一为同负载吞吐或总成本；参数规模、精度和预训练、推理机制未披露。关闭独立机制准入，保版本背景。
- **Mistral Le Chat Enterprise · 05-07 原厂日。** [产品公告](https://mistral.ai/news/le-chat-enterprise/) 同日把 Medium 3 接入企业产品，声明 Google Cloud Marketplace 可用，功能分两周推出，MCP 仍属后续。原公告把企业检索、源 ACL、审计与自托管／云托管列为产品设计。[Mistral Trust Center 更新](https://trust.mistral.ai/updates) 的具名记录 *Addition of a new subprocessor for Le Chat* 同为 05-07 发布、生效，说明使用 Merge 从已连接的第三方服务读取 ACL，所提取数据传往美国，仅在工作区启用新功能时处理个人数据。复核读取的是官方索引提供的公告正文，[Trust Center 首页](https://trust.mistral.ai/) 同样列该记录；直接请求得到 HTTP 200 的前端壳，未取得独立文章链接。该原件给出具体外部处理者和权限元数据取得路径，足以单独记录企业连接器的责任及处理边界。可以 `2+1+2=5` 作为有限设计发布，已有 [Ch76 的 Offline Ingestion](../../../../../books/part-07-agent/76-rag.md#offline-ingestion-不是预处理细节) 解释权限元数据与源身份，保持原章。原公告和子处理者记录未具证全部功能在窗口已可用、ACL 请求实际逐项执行、已有缓存正确撤权或数据都只留在某一部署区域。
- **Anthropic Web Search API · 05-07 原厂日，归 W19。** [同日发布](https://www.anthropic.com/news/web-search-api) 当前跳转作者原文，[API release notes](https://platform.claude.com/docs/en/release-notes/overview#may-7-2025) 同列 05-07 发布。核作者页 `Build with trust and control` 及前置 API 说明，支持在 Messages API 由提供方执行检索，逐步查询、引用返回、`max_uses`、域允许／禁止和组织级管理。原文明确为组织级开关。引用是可供核验的出处，实际答复和域策略的正确性仍需独立衡量；与 [Ch78 的调用准入](../../../../../books/part-07-agent/78-tool-calling.md#tool-necessity-与-execution-admission-是两个-gate)及 Observation 分责相符。03-20 [Claude 产品搜索](https://www.anthropic.com/news/web-search) 与 05-27 全计划地域扩展是不同事件，09-10 Web Fetch 更新不倒填。原源日无时区，转换可能改变单日的归属，但不会越出本周。[05-09 Daily 的 05-08 窗口保留项](../../../05/09/README.md#5-缺口与下一步) 仍缺能选定北京自然日的发布依据，无需重抓该机构每日来源或改变 Daily 状态。

## 来源停止点与代表性排除

| 来源 | 独立核对与处置 |
| --- | --- |
| SRC-MISTRAL | News 两条实际原文、API 目录与 Trust Center 声明见上。最新模型目录的次年弃用字段不作为 2025 上线证明。 |
| SRC-AI2 | 独立 HTTP 200 回读 [Latest `?o=72`](https://allenai.org/research?o=72) 日期和紧随标题，06-03 CBS → 04-28 Atlantes 跨窗。[Papers](https://allenai.org/papers) 自称精选，只提供年份／出版线索，仍为明确历史目录缺口。[五月通讯](https://allenai.org/newsletters/2025-05-newsletter) 不能确定首发，具名正文分别是 [Olmo 2 1B 05-01](https://docs.allenai.org/release_notes/olmo-release-notes/index.html#olmo-2-1b-may-2025)、[Atlantes 04-28](https://allenai.org/blog/atlantes)、[DataDecide 04-15](https://allenai.org/blog/datadecide)、[OLMoTrace 04-09](https://allenai.org/blog/olmotrace)。[Vertex 合作官方原文](https://www.googlecloudpresscorner.com/2025-03-08-Ai2-Allen-Institute-for-AI-Announces-Partnership-with-Google-Cloud-to-Accelerate-Open-AI-Innovation) 正文 04-08（路径日期不一致），[癌症研究资助原文](https://allenai.org/blog/cancer-ai-alliance) 04-04，均排除本窗。 |
| SRC-BLACK-FOREST-LABS | 重读 [Research](https://bfl.ai/research)，最早公开卡仍为 05-29 Kontext。[W18](../../2025-W18/_sources/WEEKLY_ORG.md) 的官方 Blog 日期相邻卡 01-16 和 05-29 跨本周，足以复用该目录范围。 |
| SRC-PHYSICAL-INTELLIGENCE | 公开 [Blog](https://www.pi.website/blog) 当前正常返回，05-28 → 04-22 日期可见，独立复核该段。历史 challenge 的处理同前周记录。 |
| SRC-WORLD-LABS | 重读 [Research & Insights](https://worldlabs.ai/blog)，研究 2025-09-16 → 2024-12-02，News 2025-10-28 → 2024-09-20，各自跨窗。只适用于当前目录。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 的三块日期原件中 2025-07-03 → 2024-09-04 跨窗，有限目录可复用。 |
| SRC-REFLECTION-AI | 当前 [Blog](https://reflection.ai/blog) 及 [News](https://reflection.ai/news) 在作者记录中均止于窗后。以机构域名、May 2025、技术报告主题补检未得当窗原件，继续隔离缺口。非跨窗段不授零命中。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 的正式机构启动为 2026-03-10。按公开入口不适用，不作成员工作判断。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与 [News](https://thinkingmachines.ai/news/) 当前已取日期仅止于 2025-09-10 和 10-01。核官方域名及目标月未取得同期技术原件。保留历史入口缺口。 |
| SRC-PRIME-INTELLECT | 重开 [Blog](https://www.primeintellect.ai/blog) 见 04-28 Planetary-Scale Inference 与 05-11 INTELLECT-2 相邻。[精确项目发布](https://www.primeintellect.ai/blog/intellect-2-release) 文章及 `article:published_time` 均为日期级 05-11。作者所链 [模型历史 API](https://huggingface.co/api/models/PrimeIntellect/INTELLECT-2/commits/main) HTTP 200，最早提交为 05-11 `06:20:25Z`，首个上传目录为 `99c9849036cee1fc3505405689f4469eaf8b8135`、`06:29:31Z`，转换为北京 05-11 14:29:31。提交辅助证据只说明 artifact 原件时间，据公开发布确定下一周；04-15 的训练介绍不等 05-11 权重与代码发布。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 05-12 日英文日期卡同一 CTM 事件，下一张 04-04；[CTM 正文](https://sakana.ai/ctm/) 及其论文封面均为 05-12。核 [GitHub 组织](https://github.com/SakanaAI) 与定向日期主题搜索，未发现需重开 W19 的具名发布。置顶与更新时间证据不授公开日期。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 中公开机构启动、研究目录皆为 2026，晚于窗口。按机构公开入口不适用。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 的公开机构介绍 2025-12-01，首条已取 [Publications](https://www.mindlab.im/publications) 在 2026。按机构公开入口不适用。 |
| SRC-SAND-AI | 独立正常 HTTP 读取 [MagiAttention release 第 2 页](https://github.com/SandAI-org/MagiAttention/releases?page=2)，5 条 `relative-time`，v1.0.1 05-13 `14:00:14Z` → v1.0.0 04-21 `01:51:24Z` 跨窗。[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 当前空；其 [README Release News](https://github.com/SandAI-org/MAGI-1#-latest-news) 仍有 04-30 4.5B 权重、05-14 Dify 变化，两件在窗外。[作者 Research](https://sand.ai/research/) 04-21 项目卡不能替代后到的精确论文公告。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs) 与 [EverOS Releases](https://github.com/EverMind-AI/EverOS/releases) 两份已取得目录的最早日期均在窗口之后。目录起点不能证明机构当时未发布，继续隔离历史缺口。 |
| SRC-METR | 独立重开 [Research](https://metr.org/research/) 06-05 → 04-16、[Updates](https://metr.org/blog/) 06-27 → 03-15、[Notes](https://metr.org/notes/) 至最早 08-22。定向首结果按原文做日期角色核对，未发现 W19 具名新报告；Notes 只证明所见范围。 |

保留 Ai2 Papers、Reflection、Thinking Machines、EverMind 的定点重开条件，限其可枚举的同期公开目录或具名当期官方技术原件。本记录的准入及停止点已送作者；报告的最终复核由各实际审阅范围的结果联合支持。
