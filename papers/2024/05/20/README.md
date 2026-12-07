# Daily Research — 2024-05-20

**规范：** V3
**窗口：** 2024-05-19 ～ 2024-05-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:39:39+08:00

## 1. 结论

北京时间 05-19 周日无普通 arXiv 公告。当天两份原榜回放仍显示 Friday 05-17 的 550 个榜位，三栏的作品 ID、顺序和角色与 Friday 原件相同。本窗 DataCite 登记为零，官方 OAI 的 05-19 查询也无记录。后续 Monday 公告已有独立正控。

当窗可确认的 ChatGLM3 #1223 只在两个 README 中加入 RAGFlow 外链，主分支合入落到下一窗。CogVLM2 的工件对象时钟、正式发布和转载时刻分别保留。以上材料均无当窗可采用的新家族，无 Books 改动。独立复核已通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 同期后回放](https://web.archive.org/web/20240520182349id_/https://openai.com/research/)、[官站 RSS](https://openai.com/news/rss.xml)、[API 版本日志](https://developers.openai.com/api/docs/changelog)及[Python 分发](https://pypi.org/pypi/openai/json)。Sky 原文、可读旧回放和作者公告按时钟分责。 | 受阻 | RSS 及具名原件无当窗新技术，仍缺当窗的完整 Research 目录。 |
| SRC-ANTHROPIC | [News 05-17 旧回放](https://web.archive.org/web/20240517014920id_/https://www.anthropic.com/news)、[Research 05-20 旧回放](https://web.archive.org/web/20240520143546id_/https://www.anthropic.com/research)、[平台日志](https://platform.claude.com/docs/en/release-notes/overview)及[SDK](https://pypi.org/pypi/anthropic/json)。 | 已检查 | 可读近端目录和分发无当窗独立发布，声明限实际所见栏目及版本。 |
| SRC-GOOGLE-AI | [DeepMind 出版 p4](https://deepmind.google/research/publications/page/4/)及 p5、[Blog p9](https://deepmind.google/blog/page/9/)、[Google Research 2024](https://research.google/pubs/?category=2024)、[5 月 Blog](https://research.google/blog/2024/05/)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)与[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。 | 受阻 | 所见博客及服务日期无当窗独立项，历史论文日级目录不足。Vertex 05-20 Model Garden 续项在后。 |
| SRC-META-AI | [AI Blog](https://web.archive.org/web/20240521203111id_/https://ai.meta.com/blog/)与[FAIR Research](https://web.archive.org/web/20240521211445id_/https://ai.meta.com/research/)同期近端原件、[5 月工程档](https://engineering.fb.com/2024/05/)、Llama3 与 Cookbook 主支按 UTC 窗过滤。 | 受阻 | 当期 Tech Blog 可见 05-20 hackathon 活动回顾。旧 FAIR 回放只给可见栏目，缺完整日级目录。 |
| SRC-QWEN | [Blog p7](https://qwenlm.github.io/page/7/)由 Qwen-Max-0428 夹到 Qwen-Agent 8K→1M，p6 为更晚条目，另核 [Qwen1.5/Qwen3 迁移后 Git 日期切片](https://github.com/QwenLM/Qwen1.5/commits/?since=2024-05-18T16%3A00%3A00Z&until=2024-05-19T15%3A59%3A59Z)。 | 已检查 | 可见 Blog 与指定 Git 映射无当窗新技术。 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)、[Updates](https://api-docs.deepseek.com/updates/)与 [V2 主支](https://github.com/deepseek-ai/DeepSeek-V2/commits/?since=2024-05-18T16%3A00%3A00Z&until=2024-05-19T15%3A59%3A59Z)、DeepSeek-Coder 主支。 | 已检查 | 指定主支为空，可见正式更新从 05-17 起，本窗无新条。 |
| SRC-MOONSHOT | [Kimi 日志](https://platform.kimi.com/blog/posts/changelog)04-30→05-29、[Moonshot AI 旧站回放](https://web.archive.org/web/20240519102518id_/https://www.moonshot.cn/)、[机构 Git](https://github.com/MoonshotAI)与 Cookbook 主支日期过滤。 | 受阻 | 当日旧站只返网页壳，无早期可读 Research 正文。最新补录日志和 Git 只支持已读范围。 |
| SRC-TENCENT-HUNYUAN | 按用户要求停止整源和已识别同身份。本窗未访问。 | 受阻 | 待用户解除对应停止或提供授权原件。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[官方历史新闻 p3](https://www.zhipuai.cn/zh/news?page=3)、[发布日志](https://docs.z.ai/release-notes/new-released)，CogVLM、CogVLM2 和 ChatGLM3 历史分支，实际核 [#1223](https://github.com/zai-org/ChatGLM3/pull/1223)及 CogVLM2 模型历史。 | 受阻 | #1223 只增外链。CogVLM2 现可读 05-17/18 工件日志不能确定当时已公开，作者 05-20 正式发布窗外。完整当期日级研究目录未恢复。 |
| SRC-BYTEDANCE-SEED | [2024 年官方列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)、[研究](https://seed.bytedance.com/en/research)、[Git](https://github.com/ByteDance-Seed)、[火山方舟旧发布表](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)。 | 受阻 | 论文 API 实见 47/标称 52，博客 2/31。可见 05-15 豆包服务与后续技术稿已分窗，无本窗独立项。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[站点索引](https://ernie.baidu.com/sitemap-0.xml)、[千帆版本表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[ERNIE 主支](https://github.com/PaddlePaddle/ERNIE/commits/?since=2024-05-18T16%3A00%3A00Z&until=2024-05-19T15%3A59%3A59Z)、[SDK](https://pypi.org/pypi/erniebot/json)。 | 受阻 | 可定位 05-16 128K 更新，未见目标日期的 SDK 或具名主支条。缺最早博客日目录。 |
| SRC-XIAOMI-MIMO | [官方项目](https://mimo.xiaomi.com/)、[Git](https://github.com/XiaomiMiMo/MiMo)及[初代原稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | MiMo 的初代公开工件属于 2025 年。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog) Research、双语实际新闻数据 p8–10、[技术页](https://agent.minimax.io/docs/techblog)、[机构 Git](https://github.com/MiniMax-AI)及[MiniMax 署名小海螺说明](https://developer.volcengine.com/articles/7369611869797285926)。 | 受阻 | 原署名产品正文公开于 05-17，日报窗外。当前新闻接口分页到底仍未覆盖 2024-05 的技术目录。 |
| SRC-ARXIV | [2024 同期日程](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)、[05:18Z 回放](https://web.archive.org/web/20240519051804id_/https://arxiv.org/list/cs/new)与[15:21Z 回放](https://web.archive.org/web/20240519152144id_/https://arxiv.org/list/cs/new)，前后原榜、登记和 OAI 正控。 | 已检查 | 两份目标窗回放仍是 Friday 05-17。普通公告零，旧宽榜未作为本窗队列。 |

[原件、日期对照和具体排除](../_sources/daily-20240520/SOURCE_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

无本日准入材料。

## 4. 证据与知识整合

无。本窗所见文档变更只改发现入口，未改运行契约、检索实现或实测判断。工件和服务角色已在来源旁证分开，书稿无新增机制。

## 5. 缺口与下一步

**本窗终态保留项。** 以下各项不用于正面证据、Books 或无遗漏断言。

- OpenAI、Google Research、FAIR、Kimi、智谱、ERNIE 和 MiniMax 的完整历史日级目录未恢复。各表行仅支持已读原件、目录切片和具名工件。取得当期可读一手目录、带公开时间和确切技术正文的发布条目时，只重开对应来源与角色。现有缺项不参与准入、Books 或无遗漏断言。
- [CogVLM2](https://github.com/zai-org/CogVLM2)已有更早 HF 文件与 Git 对象时钟，但当前历史缺该阶段无需额外权限可读的精确模型卡或工件公告。若取得明确在北京时间 05-19 可公开访问、能与指定文件或正文绑定的当期一手回执，仅重开该角色。05-20 作者发布另归下一份日报。
- [Seed 论文](https://seed.bytedance.com/en/public_papers)与技术博客的当期归档存在分页差额；提供缺项的原始日期与一手正文时定点重开。腾讯混元整源、已识别同族及既有停止稿维持停止，只有相应授权和必要原件到位才重开。
- 窗外线索：[OpenAI Sky](https://twitter.com/OpenAI/status/1792443575839678909)原声明落在北京时间 05-20，说明旧语音角色与用户选项；同日别把该事件计作新声学模型。[Meta Llama 3 hackathon](https://ai.meta.com/blog/llama-3-hackathon-recap-cerebral-valley/)为 05-20 活动回顾。05-20 的 arXiv 普通公告未借入本窗。

## 6. 复核

复核者：/root（非本报告作者）

结论：通过

核对 14 个每日源的实际搜索停止位、目标日两份同指纹的旧批次原榜和下一批。登记与 OAI 仅作时点辅助。复查 ChatGLM3 #1223 的开立与晚窗合并、README 局部改动，以及 CogVLM2 旧 HF 对象时间与确认发布的区别。OpenAI Sky 的确切公告角色落在下一日。没有合格候选，没有 Books 改动。V3、本地链接与 Git 空白检查通过。
