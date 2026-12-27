# Daily Research — 2023-06-05

**规范：** V3
**窗口：** 2023-06-04 ～ 2023-06-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-21T14:28:20+08:00

## 1. 结论

本窗为星期日。arXiv 同期 CS 日榜仍显示周五公告，两个 OAI 更新记录的正文均已在窗前公开。Google 官方月档无本日博客。ICASSP 的开幕日不能给 IEEE 论文定日；MLSys 五个具名材料已有早期正文，AutoScratch 的索引日期不一致，尚无证据将它或同批上线归到本窗。没有确认入选家族，无 Books 改动；来源限制见 §5，独立复核见 §6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方新闻 RSS](https://openai.com/news/rss.xml)全量响应 1,481 项，按 `pubDate` 过滤，北京 06-04 零条；窗前过程监督，窗后 06-13 API 更新 | 已检查 | 限 RSS 所载事件 |
| SRC-ANTHROPIC | [历史 News 目录回放](https://web.archive.org/web/20240117110819/https://www.anthropic.com/news)按内嵌 `publishedOn` 检查，从 05-24 两条研究到 06-13 下一条，没有本窗日期 | 已检查 | 限可恢复官方目录 |
| SRC-GOOGLE-AI | [Research Blog 2023-06 月档](https://www.research.google/blog/2023/06/?page=1)两页 16 条，末页关键相邻日为 06-02 和 06-06；[DeepMind 第 11 页](https://deepmind.google/blog/page/11/)展开 6 月相关原帖；[Publications](https://research.google/pubs/?category=2023)按 8 个主线查询翻至末页，近窗精确日期见[账本](../_sources/daily-20230605/DISCOVERY.md#google) | 已检查 | 旧 Atom 未通过阳性对照，不采用其空页；出版索引没有统一的日级首公开字段 |
| SRC-META-AI | [窗后原 Blog 首页](https://web.archive.org/web/20230604203943id_/https://ai.facebook.com/blog/)和本窗 Blog CDX 共 8 个 URL 记录，按原帖核日期；[LLaMA](https://ai.meta.com/blog/large-language-model-llama-meta-ai/)与 [MMS](https://ai.meta.com/blog/multilingual-model-speech-recognition/)为旧帖，[FAIR](https://ai.meta.com/research/)用于查主题线索 | 已检查 | 回放日期不是稿件发布日期；不能代表同期全部论文 |
| SRC-QWEN | [官方发布线](https://qwenlm.github.io/blog/qwen/)首个开放 Qwen 帖为 08-03；[阿里集团](https://www.alibabagroup.com/zh-HK/document-1601023145790144512)和[听悟技术产品日志](https://help.aliyun.com/zh/tingwu/release-notes)回查 06-04 附近，听悟公测为 06-01 | 已检查 | 仅及当期具名官方模型和产品线索 |
| SRC-DEEPSEEK | [官方模型披露](https://www.deepseek.com/en/transparency/)及 [DeepSeek-Coder 原仓 11-02 首提交](https://github.com/deepseek-ai/DeepSeek-Coder/commit/a4ba628dfdc2e56f1fd6cdd86df103ce4d3df73e)均不能支持当窗技术稿 | 已检查 | 产品/代码史不能确定团队成立或所有论文日期 |
| SRC-MOONSHOT | [官方里程碑](https://www.moonshot.ai/about)、[平台博客](https://platform.kimi.com/blog)及 [MoonshotAI](https://github.com/MoonshotAI)限长上下文、模型和 Agent 定点查 06-04；春季成立、Kimi 10 月亮相，没有当窗技术原件线索 | 已检查 | 现行入口不等于完整的 2023 论文索引 |
| SRC-TENCENT-HUNYUAN | 用户授权暂停，未查主站或备用入口 | 受阻 | 仅明确解除暂停才重开；不作本窗覆盖或零命中断言 |
| SRC-ZAI | [官方研究目录](https://www.zhipuai.cn/zh/research)和 [ChatGLM-6B 原仓历史](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-06-03&until=2023-06-05)；唯一可见近窗提交为北京 06-05 下午 | 已检查 | API 限流，使用原仓 HTML；提交日期不等于发布 |
| SRC-BYTEDANCE-SEED | 英文 [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10)页 0/10 返回同一组 11 个具名实体；最近两篇作者原稿均窗外。历史 `total=12` 仍只可见 11 个实体 | 受阻 | 只有历史差额项缺身份；重开条件见 §5 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[当前原仓分支](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-06-03&until=2023-06-05)和 [legacy/develop](https://github.com/PaddlePaddle/ERNIE/commits/legacy/develop/?since=2023-06-03&until=2023-06-05)近窗页面无提交；[官方季报](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)把 ERNIE 3.5 上线记为 5 月 | 已检查 | API 限流，直接回到原仓 HTML；分支切片不等于历史发布总表 |
| SRC-XIAOMI-MIMO | [小米官方首发回顾](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)与[作者论文](https://arxiv.org/abs/2505.07608v1)均指向 2025 模型线 | 不适用 | 仅限 MiMo 模型线 |
| SRC-MINIMAX | [双语研发入口](https://www.minimax.io/blog)及[公司里程碑](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)：abab5.5 为 5 月、Talkie 为 6 月产品上线，未查到 06-04 具日的机制原件 | 已检查 | Talkie 不是具备新模型机制的公开技术稿，不给月级事件补日 |
| SRC-ARXIV | [14:35 UTC](https://web.archive.org/web/20230604143513id_/https://arxiv.org/list/cs/new)和 [15:32 UTC](https://web.archive.org/web/20230604153237id_/https://arxiv.org/list/cs/new)为窗内回放，均为 06-02 组，共 817 个榜单 ID；另核两个 OAI 更新及登记范围，见[账本](../_sources/daily-20230605/DISCOVERY.md#arxiv) | 已检查 | 公告日、OAI 更新日、DOI 登记时点分开，无本窗特殊公告信号 |
| SRC-MLSYS | [2023 官方日历](https://mlsys.org/Conferences/2023/Dates)与[会程](https://mlsys.org/virtual/2023/calendar)，核 5 个 MoE、训练和通信原稿；[AutoScratch 旧预目录](https://web.archive.org/web/20230606091720id_/https://proceedings.mlsys.org/paper_files/paper/2023/hash/627b5f83ffa130fb33cb03dafb47a630-Abstract-mlsys2023.html)与 OpenReview 日期字段不一致 | 受阻 | 议程日、预目录引文字段和后补索引不证明正文上线日；缺口限约定主题的当窗首发/实质修订 |
| 表外：[IEEE ICASSP 2023](https://xplorestaging.ieee.org/document/10096435) | 因 06-04 会期起点定点核语音表示、编解码、鲁棒性主题的正式原件；所核 Xplore 条目 `Date Added` 为 05-05，另有更早作者原稿 | 已检查 | 限具名主题项，不把开会日或单篇记录外推为整会批次 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

暂无确认落窗的入选材料。

## 4. 证据与知识整合

本窗没有确认候选。未用窗外首发或日期不明的会议版推导长期结论；具体原件、日期口径与排除理由见[来源账本](../_sources/daily-20230605/DISCOVERY.md)。暂无 Books 改动；如恢复有实质增量的窗内材料，先协调对应 Stable Node 的写入 ownership。

## 5. 缺口与下一步

**本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言：**

- **外部保留：Seed 2023 目录旧计数差额。** 旧 `total=12`，官方原响应仅展示 11 个 ID。只在取得能绑定缺项 ID、作者稿身份与日期的官方历史条目、缓存或归档后，重开[账本 Seed 段](../_sources/daily-20230605/DISCOVERY.md#seed)。这是一项跨日相同的来源缺口，不另发材料请求，不用于候选、Books 或覆盖结论。
- **外部保留：MLSys 2023 约定主题的公开批次，具名项 AutoScratch。** [会议正文](https://proceedings.mlsys.org/paper_files/paper/2023/file/9d32b9324a89001520ae456b9e5ec73b-Paper-mlsys2023.pdf)可读，但两处索引日期和首份可得的 06-06 归档不能确认 06-04 公开。接受主办方带日期的上线公告、可夹定该窗的历史目录/正文或具名作者精确首次版本。仅重开[账本相关主题](../_sources/daily-20230605/DISCOVERY.md#mlsys--icassp)，不把早稿重列为候选，不扩大会议扫描。
- 腾讯混元维持用户授权暂停。不扩到其他日期、Weekly、arXiv Catchup 或超出授权范围的主题。

## 6. 复核

复核者：主协调会话（非本日报及来源底稿作者）
结论：通过

独立解析当窗两份 arXiv 回放及窗外对照，逐个有序 ID 与 06-02 留存榜相同，各 817 个唯一项；重算美东下一常规公告为北京 06-05 08:00。核 06-04 OAI 两个更新及各自窗前 DOI 登记，未将更新时钟当公告。机构按目录、来源缺口和会务抽核：重取 Google 月档第 2 页并核 06-02/06-06 之间无新卡，复算 OpenAI RSS 当窗 0，读 Seed 旧 12/11 和现 11/11，确认缺口不是可翻页。对读 MLSys 早稿、会务五个家族的身份、官方会议日期及两条 06-06 抓取记录，另核 AutoScratch 的会务身份和存档日期字段；都不足以把会议批次或具名修订归到本窗。没有已知落窗候选、没有 Books 写入；不把抽查或现代入口外推为同期全量覆盖。
