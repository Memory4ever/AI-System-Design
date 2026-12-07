# 2024-04-01 Daily 来源发现

本次执行检查：2026-12-03T10:13:51+08:00。窗口仅北京 2024-03-31，从 00:00 到次日 00:00 左闭右开；未沿用其他日期报告的结论。

## arXiv：公告边界与具名反证

目标窗转换为 UTC `[2024-03-30T16:00:00Z, 2024-03-31T16:00:00Z)`，或纽约夏令时 `[2024-03-30 12:00, 2024-03-31 12:00)`。核对 [arXiv 公告与 ID 规则](https://info.arxiv.org/help/availability.html)及[历史文档内容](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：周五、周六不作常规公告；周日首个时点为 ET 20:00，即北京 04-01 08:00。官方列表标题日期、实际档案抓取时间、提交时间、常规公告时点不是同一字段。

| CS 公告原榜标签 | 官方原榜归档及 New / Cross / Replacement 完整计数 | 捕获原件 SHA-256 |
| --- | --- | --- |
| Fri, 29 Mar 2024 | [20240329190813](https://web.archive.org/web/20240329190813id_/https://arxiv.org/list/cs/new)，385 / 48 / 251；原榜总数 684 | `474df80f587abb1a0c3f61e82c6908ec8799746e4478e51debf79d1cca61cd72` |
| Mon, 1 Apr 2024 | [20240402020025](https://web.archive.org/web/20240402020025id_/https://arxiv.org/list/cs/new)，287 / 36 / 210；原榜总数 533 | `3bd3d23cb624c0ac57c35b7643ce6f09e916cae0f468965dbfa1808e33110c55` |

用全部三组页首日期和条数核对相邻边界。关注范围仍是 `cs.CL/LG/DC/AI` 的语言模型、训练、推理、并行与 Agent，`cs.CV/RO` 的多模态、世界模型与 VLA，`cs.AR/PL/OS/PF` 的 kernel、编译和运行时，`cs.IR/MA` 的 RAG、记忆与协作。本窗无常规公告批次，未将相邻榜 1,217 行转成题摘筛选队列；只抽取相关具名边界材料并核其精确身份。没有使用 Catchup。检索词只是辅助，举例为 *text embedding distillation/retriever* 与 *reference resolution/screen context*。

| 具名材料 | arXiv v1 提交（UTC）与公告依据 | 本窗判断 |
| --- | --- | --- |
| [Gecko, 2403.20327v1](https://arxiv.org/abs/2403.20327v1) | 03-29 17:56:40 UTC，在纽约周五 14:00 前；列于 04-01 标签的 New 组；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2403.20327) 为 `arxiv.content` / `findable`，`registered=2024-04-01T02:11:17.000Z` | 日期限定为北京 04-01；[DeepMind 目录](https://deepmind.google/research/publications/85521/)虽标 03-29，View publication/Download 都指向 arXiv，未证该日另发全文。[Google Cloud 技术发布](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-announces-new-text-embedding-models)是 04-10 的另一事件 |
| [ReALM, 2403.20329v1](https://arxiv.org/abs/2403.20329v1) | 03-29 17:59:06 UTC，在同一纽约提交截止前；同一 New 组；[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2403.20329) 同为 `arxiv.content` / `findable`，`registered=2024-04-01T02:11:20.000Z` | 日期限定为北京 04-01；[Apple 出版条目](https://machinelearning.apple.com/research/realm-reference)标 2024-08，未见本窗独立全文事件 |

两篇的常规最早界为北京 04-01 08:00，DOI 登记推得的最晚界同为北京 04-01 10:11 左右。这里只确定 Beijing 自然日，不把该时点当作实际公开时刻；读相邻原榜题摘是为了辨别相关性与正确转接，不是本窗贡献或证据审阅。

另以 [DataCite REST](https://api.datacite.org/dois) 查 `client-id=arxiv.content`、`state=findable`、`page[size]=3`，目标 `query=registered:[2024-03-30T16:00:00.000Z TO 2024-03-31T15:59:59.999Z]`，页 1 返回 `total=0,totalPages=0,data=[]`；同参数改为相邻正控 `[2024-04-01T00:00:00.000Z TO 2024-04-01T15:59:59.999Z]`，返回 `total=676,totalPages=226`，样例 `2403.20299` 登记于 `02:10:38Z`，状态为 `findable`。正控只验证有界查询，不翻另日分页。[字段说明](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)规定使用 `registered`，不替换为 `created` 或 `published`。DOI 查询不能检出没有新 DOI 的修订、撤回或非 arXiv 首发；前两类按公告边界处理。

## 机构入口与停止点

| 来源 | 实际读取和停止依据 |
| --- | --- |
| OpenAI | [Research](https://openai.com/research/)加[官方 RSS](https://openai.com/news/rss.xml)按 03-28～04-02 的日期和主题截取：03-28 1 条、03-29 1 条、04-01 2 条、04-02 1 条；03-31 无 feed 条目。点验 [Voice Engine](https://openai.com/index/navigating-the-challenges-and-opportunities-of-synthetic-voices/)为 03-29 官方原帖，04-01 的上手流程与客户案例不是本窗研究 |
| Anthropic | [Research](https://www.anthropic.com/research)和 [News](https://www.anthropic.com/news?subjects=alignment)查模型、可靠性及系统主线；核 [03-25 第三方测试政策](https://www.anthropic.com/news/third-party-testing-as-a-key-ingredient-of-ai-policy) 与 [04-02 可靠性研究条目](https://www.anthropic.com/research/many-shot-jailbreaking)官方日，不展开窗外研究正文 |
| Google | [DeepMind 博客第 9 页](https://deepmind.google/blog/page/9/)已跨到 2024-02，目标邻近 SIMA（03-13）及高级助手伦理（04-19）；[Google Research Blog](https://research.google/blog/) 2024 年 3/4 月两块档案，3 月最后卡片 03-29，4 月最早卡片 04-09。论文目录按标题线索回核 Gecko 两个正文入口，并核 [Google Publications](https://research.google/pubs/)的 NLP、信息检索及系统入口只做定点补线索，不以索引页面宽度代替完整日历 |
| Meta | [Research](https://ai.meta.com/research/)和[发布档第 8 页](https://ai.meta.com/blog/?page=8)原始页中，定点核 [SceneScript](https://ai.meta.com/research/publications/scenescript-reconstructing-scenes-with-an-autoregressive-structured-language-model/)与 [OpenEQA](https://ai.meta.com/blog/openeqa-embodied-question-answering-robotics-ar-glasses/)两条相关日界；无该日发布条目，未遍历全年研究目录 |
| Qwen | [Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)可见五项，目标夹在 [MoE](https://qwenlm.github.io/blog/qwen-moe/) `2024-03-28 11:31:44 +0800` 与 [32B](https://qwenlm.github.io/blog/qwen1.5-32b/) `2024-04-02 13:33:00 +0800`；核两篇官方发布日期后停止 |
| DeepSeek | [官网](https://www.deepseek.com/)、[API 更新日志](https://api-docs.deepseek.com/updates/)只到 2024 年 5 月可见旧条目；官方 [DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math) 链接 `2402.03300`，[V2 README](https://github.com/deepseek-ai/DeepSeek-V2#2-news)明确写 05-06 发布。旧家族的身份边界可核，不用两项代表 03-31 的全量目录 |
| Moonshot | [平台 Blog](https://platform.kimi.com/blog)可见最早具名项 [05-29 API 更新](https://platform.kimi.com/blog/posts/kimi-api-update-amazon-cloud-china-summit)；[Kimi 研究旧端](https://www.kimi.com/blog/)列到 06-26 Mooncake，均未覆盖日期。GitHub Repository Search `q=org:MoonshotAI created:<=2024-03-31`，第一页 `per_page=6`，完整回 6；只定点查看 API 目录、Cookbook 和 Koishi 相关仓，非历史全库扫描。GitHub commits 查 `since=2024-03-30T16:00:00Z`、`until=2024-03-31T15:59:59Z`、`per_page=10`，唯一可见窗内相关变更是下表 README patch |
| Z.ai | [官方 Research](https://www.zhipuai.cn/zh/research)、“全部”列表与[发布说明](https://docs.z.ai/release-notes/new-released)不含 2024-03；具名倒查 [GLM-4](https://github.com/zai-org/GLM-4)（开源 06-05，技术报告 06-18）、[CogView3](https://arxiv.org/abs/2403.05121)的 03-08 提交及后来的[出版记录](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/9827_ECCV_2024_paper.php)；不把提交日当公告或给目录补全背书 |
| ByteDance Seed | [Research](https://seed.bytedance.com/en/research)与 [Publications](https://seed.bytedance.com/en/public_papers)用同一 2024 年原始分页切本日；见下 |
| 百度 | [技术入口](https://ernie.baidu.com/blog/zh/)指向[研究目录](https://ernie.baidu.com/zh/research/)，可见列表旧端是 2025-06-30 的 ERNIE 4.5；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)为后来的 4.5/ERNIEKit 官方仓，[2024 Q1 AI Cloud 小节](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-first-quarter-2024-results)仅按季度描述轻量模型与 MaaS，不能解析到日 |
| 小米 MiMo | [MiMo Paper](https://mimo.xiaomi.com/)与[首代官方仓](https://github.com/XiaomiMiMo/MiMo)、[2025-05 技术报告](https://arxiv.org/abs/2505.07608)定位来源代际；未把 Xiaomi 的其他项目一并认作不存在 |
| MiniMax | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)、[Code Tech Blog](https://code.minimax.io/docs/techblog)之可见研究流未到 2024-03；历史组织仓查询 `org:MiniMax-AI created:<=2024-03-31` 无当前匹配，不等于当时无发布。没有找到可验的本日技术原件后停止 |

检索补线索：限定 2024-03-30～04-01 邻接日期，以主线主题和精确来源域名找机构原帖，使用搜索首批代表结果而非全网翻页。搜索摘要或后来转载不作为公开、修订、无遗漏的证据。未请求暂停源及其等价入口。

### Seed 目录

将官方 [2024 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)与[博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)的原回包重切目标日，`x-tt-locale: US`，`sub_article_list` 缺失视作本页无返回项，`ArticleMeta.PublishDate` 毫秒转 UTC+8 后比较日期：

| 类型 | 实际页数及每页条数 | API total | 停止点及窗内记录 |
| --- | --- | ---: | --- |
| 论文 | `0:19,20:18,40:10` | 52 | `40 → ""`；末页近邻 03-20 Magic-Me（ID 75）、04-09 Magic-Boost（ID 74），47 实返项无 03-31；差 5 |
| 博客 | `0:2,20:0` | 31 | `20 → ""`；2 实返项为 10-11 到 12-12，均不落窗；差 29 |

这些字段是站内卡片日期，不能替代论文正文首公开。只对本日切片和计数做判断；未返回的记录不计为已排除。

## 首批校准与分层排除

首批拟入选为空，先把“周末是否误与北京日对齐”“官方目录页日期是否等于全文首发”“厂商仓内更新是否真的改变系统约束”交独立复核人，之后继续机构边界检查。相关日期样本和安全／可靠性边界不靠数量抽检带过。

| 样本 | 排除理由及边界 |
| --- | --- |
| Gecko 与 ReALM | 相关题摘确有检索蒸馏、非对话实体编码的机制信号；仅因已知正文事件均属北京 04-01 而转接，不把它们误写成低贡献，也不在本窗打分 |
| OpenAI Voice Engine；Anthropic 04-02 可靠性研究 | 两份官方条目均窗外；不把敏感材料的后来推荐当本窗新限制，也不复述操作内容 |
| Qwen1.5-MoE/32B；Meta SceneScript/OpenEQA | 首发原文日期明确分列窗口前后；处置是日期排除，不做跨日重复审阅 |
| [MoonshotAI awesome-moonshot-api `412b330` 原始 GitHub API](https://api.github.com/repos/MoonshotAI/awesome-moonshot-api/commits/412b330015fd39eb9a6dfd020b39bd013a5ecaf4) | 唯一文件 `README.md`，在既有应用目录加一个 Kimi Copilot 商店链接。原始提交字段 `2024-03-31T15:33:45Z` 即北京 23:33:45；不代表扩展产品的首次发布日期。没有 API 契约、模型机制、可复查的 Agent 系统设计或可靠性增量，按原始变更内容关闭，不因机构身份进入候选 |
| Seed 论文与博客差额、百度 Q1 ERNIE | 覆盖或日期缺证，不是窗内已排除项，也不是零命中结论；重开条件在日报 §5 |
