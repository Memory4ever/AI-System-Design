# Daily Research — 2024-04-01

**规范：** V3
**窗口：** 2024-03-31 ～ 2024-03-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:13:51+08:00

## 1. 结论

在本窗可核验的公开材料中，未发现改变 AI-System-Design 现有机制判断的候选。机构来源确认一条窗内变更：MoonshotAI 的 API 项目目录只增加一个第三方扩展链接，不是模型、API 或 Agent 机制的变更。arXiv 常规公告不落入北京 3 月 31 日；相邻原榜以及有正控的 DOI 登记补检支持这一范围判断，不足以断言其他渠道没有首发。

本窗入选 0 个材料家族，标准或深入审阅 0 个，Books 无需改动。独立复核通过；历史目录未覆盖部分和 Seed 回包计数差额已隔离，未计为零命中。

## 2. 来源覆盖

查询、停止点、日期反证及排除依据见[发现记录](../_sources/daily-20240401/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 及官方新闻 RSS 的 03-28～04-02 切片；03-29 Voice Engine，04-01 两条其他公开项，未见 03-31 条目 | 已检查 | 无本窗具名缺口；RSS 只覆盖公开 feed |
| SRC-ANTHROPIC | Research 及 News 的相关研究／可靠性切片，核 03-25 与 04-02 相邻公开条目 | 已检查 | 无本窗具名缺口 |
| SRC-GOOGLE-AI | DeepMind News 第 9 页 2024-03/04 边界、Google Research Blog 两月切片、论文入口具名核 Gecko；其 03-29 官方目录只提供摘要，正文按钮均指向 arXiv | 已检查 | 不以当前论文索引推断所有历史首发；Gecko 日期边界见 §5 |
| SRC-META-AI | Meta Research 及 Blog 第 8 页 2024 档，相关条目夹于 03-20 SceneScript 与 04-11 OpenEQA | 已检查 | 无本窗具名缺口；边界只针对已检查发布目录 |
| SRC-QWEN | Qwen Blog 第 8 页中 Qwen1.5-MoE（03-28）与 Qwen1.5-32B（04-02）为相邻条目，定点核原帖 | 已检查 | 无 |
| SRC-DEEPSEEK | 官网、API 更新日志旧端、DeepSeekMath 与 DeepSeek-V2 官方仓原件；未见 03-31 技术发布 | 受阻 | 现行日志未覆盖 2024-03，见 §5 |
| SRC-MOONSHOT | Kimi 研究、开放平台 Blog 历史端，MoonshotAI 官方组织既有 API/应用仓的窗内查询与具名 README patch | 受阻 | 可见窗内更新已关闭；Blog 的 2024-03 原始切片未恢复 |
| SRC-TENCENT-HUNYUAN | 按本批授权暂停，不请求来源及等价入口 | 受阻 | 不把授权暂停当历史不存在或零命中，见 §5 |
| SRC-ZAI | 官方 Research、发布说明及历史 GLM-4、CogView3 具名原件 | 受阻 | 现行目录未覆盖 2024-03，见 §5 |
| SRC-BYTEDANCE-SEED | 官方 2024 论文游标 0/20/40、博客 0/20 到空游标；按 `ArticleMeta.PublishDate` 换北京日，返回项无 03-31 | 受阻 | 论文实返 47/52、博客实返 2/31；未返条目日期和主题未知，见 §5 |
| SRC-BAIDU-ERNIE | ERNIE 研究、`PaddlePaddle/ERNIE` 及百度 2024 Q1 官方回顾；Q1 多个轻量模型仅有季度口径 | 受阻 | 无首发日和对应技术原件，见 §5 |
| SRC-XIAOMI-MIMO | MiMo 官网及首代 [MiMo-7B 技术报告](https://arxiv.org/abs/2505.07608) 和[官方仓](https://github.com/XiaomiMiMo/MiMo)；该具名来源的首代公开材料在 2025 年 | 不适用 | 不外推到小米其他团队 |
| SRC-MINIMAX | 中英文 Tech Blog、MiniMax Code Tech Blog、官方组织历史边界；可见研究稿未覆盖目标日 | 受阻 | 未恢复 2024-03 按日技术发布原件，见 §5 |
| SRC-ARXIV | 依历史日程复算 EDT；相邻 CS 原榜标签 03-29、04-01，无目标窗常规批次。后者 2 个日期正控用 v1 与 DOI 登记交叉确认 | 已检查 | 不以提交、Cross-list 或榜日期标签代替公开日；不覆盖非 arXiv 首发 |
| 补检：[DataCite](https://api.datacite.org/dois) | 查目标 UTC 窗的 `arxiv.content` findable DOI 登记，0 条；同查询相邻正控返回 676 条 | 已检查 | 只约束 DOI 登记及组合归属，不检出没有新 DOI 的修订 |
| 表外：[Apple ML Research](https://machinelearning.apple.com/research/realm-reference) | 由 arXiv 具名触发，只核 ReALM 官方发表条目及原预印本标识 | 已检查 | 机构页为 2024-08 出版；未作全站扫描 |

其他按需源未发现本窗相关会议批次、重要 release、RFC 或证据依赖，不另扫；每周源及指定暂停来源不在本次范围。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无入选项。窗内 MoonshotAI 的单行目录变更及相邻资料的排除原因见[发现记录](../_sources/daily-20240401/DISCOVERY.md#首批校准与分层排除)。

## 4. 证据与知识整合

没有通过日期与贡献两道门槛的材料，因此没有评分、实验证据审阅或可进入 Books 的新命题。目录、DOI 和提交日志在本日只做身份、日期或覆盖判断，不证明系统性能。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。没有尚可执行的窗内待办。

- [DeepSeek 更新日志](https://api-docs.deepseek.com/updates/)、[Kimi 开放平台 Blog](https://platform.kimi.com/blog)、[智谱研究](https://www.zhipuai.cn/zh/research)和 [MiniMax Tech Blog](https://www.minimax.io/blog) 的可见旧端不足以恢复 03-31 按日的原始研究／发布切片；官方仓和具名旧材料只约束对应家族。若取得各源当时按日的官方 feed／目录快照，或带日期的原始技术发布、对应版本说明，只重开具体来源的 03-31 切片。
- [ByteDance Seed 论文与博客回包](../_sources/daily-20240401/DISCOVERY.md#seed-目录) 已到空游标，但实际条数分别比 `total` 少 5 和 29；无法以未返回项目断定本窗无命中。取得可解析的差额项标识、标题及日期，或能解释服务端总数与发布态过滤差额的同版官方原件后，只重开相应项目。
- [Baidu 2024 Q1 ERNIE 记录](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)只说明季度内发布过轻量模型及 MaaS 变化，季度结束日不是发布日期。取得带模型或接口版本、日期与核心变更的官方原帖、公告快照或原始制品后，定点核 03-31 的日期和贡献。
- 腾讯混元暂停访问；只在用户明确解除后回接 §2 的该来源，不经等价材料代取。没有具名线索需要访问暂停的 OpenReview 对象。

窗外转接（不阻塞本窗，也不移动已有候选）：[Gecko v1](https://arxiv.org/abs/2403.20327v1) 与 [ReALM v1](https://arxiv.org/abs/2403.20329v1) 的可确认 arXiv 事件均在**北京 04-01**，仅供 04-02 日报去重及独立准入；如另取得能独立证明更早同核心正文的存档，再定点检查日期，不能用机构摘要日期或后来出版替代原始公开事件。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

逐项核过 14 个每日入口及实际补检范围、周末两份原榜与双时区窗口。相邻正控验证 Gecko/ReALM 均不属于本窗；DataCite 只佐证登记未命中，不凭它证明其他渠道无发布。独立回读 MoonshotAI [精确提交 patch](https://github.com/MoonshotAI/awesome-moonshot-api/commit/412b330015fd39eb9a6dfd020b39bd013a5ecaf4.patch)，单行扩展链接没有模型/API 合同变更。机构样本检查 Feed、榜单页、官方仓和目录缺口，不把暂停或缺页误记为没有命中。无新增证据审阅或 Books 修改。V3、链接与空白检查通过。
