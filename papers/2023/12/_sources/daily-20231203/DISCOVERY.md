# 2023-12-03 Daily：周末发现与首批准入

来源 2023-12-02 BJT，UTC `[2023-12-01T16:00Z, 2023-12-02T16:00Z)`。检查 2026-12-09 22:22–22:24 +08:00。未用 Catchup，未访问暂停的混元。

## arXiv：同期实榜无新常规批次

[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231202&to=20231202&output=json&filter=statuscode:200) 确认并实取 [05:05:29Z](https://web.archive.org/web/20231202050529id_/https://arxiv.org/list/cs/new) 和 [15:47:43Z](https://web.archive.org/web/20231202154743id_/https://arxiv.org/list/cs/new)，均 200，分别 1394786、1394848 bytes，SHA-256 `05044563b0dee90d33c59ccf20f1af27637e83bfd1d6f4548f925f6b5c637404`、`c1acb9c0e253915ce91e62e1d477767dbdc77569854f8853255f51b89785e671`；三栏均为 Fri, 1 Dec 23，385/68/243，编号与 ID 同序到 #696。主覆盖为 CS 同期公告中 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 主题，不重筛前日榜、不将 696 当本日发现数。按[同期官方日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md) 对照，星期五 ET 不安排常规公告；例外信号另用具名记录核，不能以日历推出没有任何材料。

[DataCite arXiv 前缀及本窗 registered 搜索](https://api.datacite.org/dois?query=prefix:10.48550%20AND%20registered:%5B2023-12-01T16:00:00Z%20TO%202023-12-02T16:00:00Z%5D) 实得 `total=0`，只作登记交叉检查，不是公告零命中证明。同一种查询已用 [2311.18556](https://api.datacite.org/dois/10.48550/arxiv.2311.18556) 的确切字段校验上个公告日能返回具名对照；本窗结论以两次原榜、日程和具名补检为依据。

## 首批与代表排除

| 原始事件 | 初筛与拟核问题 |
| --- | --- |
| [AirLLM 2.0.0 PyPI 精确版本](https://pypi.org/pypi/airllm/2.0.0/json) / [维护方发布账](https://github.com/lyogavin/airllm#updates) | 显存吃紧的逐层载入会转出权重搬运瓶颈 → 2.0 发布账称加入压缩，可改变磁盘/内存/解码成本的分配 → 核精确版本压缩与载入边界、对照是否同模型和测法。PyPI wheel/sdist 原始上传分别为 `2023-12-02T03:12:11.156241Z` / `03:12:12.956021Z`，均在本窗；只确证 PyPI 2.0.0 工件事件，不把 README 的 12-01 标签改写为同一发布日，也不把 README 12-02 safetensors 或 12-18 prefetch 默认为 2.0.0 已有。作者 3x 只是待核主张。 |
| [RLHF and IIA](https://deepmind.google/research/publications/63806/) | 原题摘有机制反例，不能做普通主题排除；DeepMind 页面显示 12-02，但正文链接到 [2312.01057](https://arxiv.org/abs/2312.01057v1)，该日期也被 arXiv 标为 v1 提交时间（12-02 08:04:29Z）。[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2312.01057) 的 `registered=2023-12-05T03:13:29.000Z`，`arxiv.content/findable`；定点核到 [12-05 同期原榜 New #109](https://web.archive.org/web/20231205050347id_/https://arxiv.org/list/cs/new#item109)。确认 arXiv 事件不属于本窗，作者目录未承载不同的正文。只有取得本窗同步公开的作者稿、或能够证明目录页本日实际发布的同期快照，才重开此处独立首公开判断。 |
| [OpenAI 社区线程](https://community.openai.com/t/foundational-must-read-gpt-llm-papers/197003?page=3) | 12-02 评论引用既有 GAIA 等材料，不是机构研究发布，补检发现不入候选；不采安全敏感实操论述。 |
| [Meta AI 归档第 8 页](https://ai.meta.com/blog/?page=8) | 相邻站方日期 11-30 FAIR 回顾、12-04 AI Alliance，未给 12-02 事件；前者是组织周年回顾，不按重索引当新机制。 |

## 机构入口与待补

- OpenAI/Anthropic/Google/Meta：官方域检索精确日期 `"December 2, 2023"` 和模型研究、训练、Agents，回到官方页。除上列，[OpenAI API 2023-12 changelog](https://developers.openai.com/api/docs/changelog#december-2023) 只辅助产品事实；[Anthropic](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions) 主题线索实为 12-07；[Google Research 2023 年 Blog](https://research.google/blog/2023/) 与 [DeepMind publications p8](https://deepmind.google/research/publications/page/8/) 交叉查，唯一日期同名的 DeepMind 线索按上处置。OpenAI/Anthropic 不将域名检索无命中作为完整历史目录。
- 其余用 `"2023-12-02"` 加模型、发布、技术主题限定官方机构域，再从项目原发归档补。查到 [Qwen 原账](https://github.com/QwenLM/Qwen#news-and-updates) 的日期边界为 11-30（1.8B/72B）到下一个后续条目；[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) 有同期项目，需补 DeepSeek LLM 精确发布账和12月日期邻项。[Kimi Platform](https://platform.kimi.com/blog) 实际末条 2024-05-29；[Moonshot 原机构](https://github.com/MoonshotAI) 当前 Research 不足以恢复 2023，待定点公告。智谱研究首屏目前只至 2025-12-09，另核 [THUDM AlignBench](https://github.com/THUDM/AlignBench) 官方历史，不以新版目录给 2023 结论。
- [Seed 当前模型目录](https://seed.bytedance.com/en/seed_model_portfolio) 和 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 均不足以证明 2023-12-02 无发布；仍查早期对应原入口/同窗日期。MiMo [站方首页](https://mimo.xiaomi.com/) 实读，查前代发布标识后才能记不适用；MiniMax [2024-08-31 站方发布](https://www.minimax.io/news/3-billion-interactions) 证团队早已存在，但不证该站 2023 覆盖，继续找 abab 同期研究事件。混元暂停不访问。
- 尚未确认清单内按需触发；表外 AirLLM 是精确版本的公开工件，不扩大到项目全集。检索/出版窗口尚未全面收口；待非作者准入校准，之后复核 2.0.0 精确代码/实际可比较的代价及 Books 判断。

## 机构恢复补核

- 2026-12-09 22:29 +08:00，[Seed 2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 实际返回 `BaseResp.StatusCode=0,total=12,has_more=false,next_page_token=""`，但整个对象没有文章条目列，不能核题名与日期；`lang=zh/en`、`language=zh`、`locale=zh-CN` 的同查询仍无记录。将 `article_type=2` 仅作为博客侧补检时返回 `total=0` 及空条目，不可据此宣告 12-02 无研究。只在完整 US/CN 年度记录或日期可核的原文恢复后重开相应主题。
- [千帆 2023-12 功能发布记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 逐日表从 12-29 读到最低 12-07，再跳为 11-30；12-02 没有千帆变更条目。只覆盖这份平台变更表，不替代历史 ERNIE Research；若取得记录的缺页或旧 Research 发布原件则定点恢复。12 月其它日期不算本窗触发。
- Kimi 定点查 [新功能发布历史](https://platform.kimi.com/blog/posts/changelog) 也只回到 2024 平台，12 月 2 日条目是 2024，不能移到 2023。尝试官方 GitHub API 的 `commits?until=2023-12-02T16:00:00Z&per_page=3` 补 DeepSeek-Coder、DeepSeek-LLM、ChatGLM3、MiMo 的仓库近窗线索均为 HTTP 403，不把接口限制写成没有变更。下一停点是可读历史快照或产品正式发布历史，而不是重跑同查询。

## AirLLM 2.0.0 精确工件

- 2026-12-09 22:40 +08:00，依据 [PyPI JSON](https://pypi.org/pypi/airllm/2.0.0/json) 下载的 `airllm-2.0.0-py3-none-any.whl` SHA-256 `e82b7895f15d6f027f64667814e8650cbdf42b36bafb3cfada418867926ff60e`。静态解包、不执行。`airllm/airllm.py` 81–124 确认从 CPU 端 safetensors 分片读取，并把量化 payload/状态送到 CUDA 解压；144–166、205–222 为压缩/保存分层制品，351–361、452–471 为逐层重构/装载/执行。这一制品已含 safetensors，不另给 README 后记计一项；不认为后续 prefetch 已包含。
- `METADATA` 的 up to 3x 无足以绑定同一模型、硬件、存储、序列和精度目标的端到端测试。结论只限供给路径和算子表示的区别，不报净速、可运行模型上界或精度保真。

## 机构历史入口收口

- OpenAI [CDX 精确 Research 路径](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&matchType=exact&from=20231128&to=20231206&output=json&filter=statuscode:200&limit=6) 无本窗快照，但实取两个相邻原件 [12-01T00:37:34Z](https://web.archive.org/web/20231201003734id_/https://openai.com/research) 和 [12-04T20:13:22Z](https://web.archive.org/web/20231204201322id_/https://openai.com/research)，均是 Research index，解析 20 个研究路由及标题完全同序（导航 overview 不计），止于语言不确定性标题。窄查 API 变更日志同窗两边为 11-30 Deno SDK、12-14 工具参数；社区线索排除。只证明实际可见目录与 API 表，不能排除索引外短暂发布。
- Anthropic 主题筛的 [Newsroom 旧切片](https://www.anthropic.com/news?subjects=alignment) 曾能读到 11 月/12 月条目，今页交叉原件为 [11-21 Claude 2.1](https://www.anthropic.com/news/claude-2-1)、[12-06 长上下文提示](https://claude.com/blog/claude-2-1-prompting) 与 [12-07 评价](https://www.anthropic.com/news/evaluating-and-mitigating-discrimination-in-language-model-decisions)，均不进本窗。`www.anthropic.com/research` 的 11-28～12-08 CDX 输出 `[]`；剩余范围只有新取得的同期 Research 可见页或具名首发才重开。
- DeepSeek [LLM 7B Base 主支提交](https://huggingface.co/deepseek-ai/deepseek-llm-7b-base/commits/main) API 8 条，`11-29T03:08:22Z` 初始到 `11-30T03:06:57Z` tokenizer；[Coder 6.7B Base 主支](https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-base/commits/main) 同法返回 10 条，2023 年近窗最后条 `11-05T10:26:13Z`，后续条目跨到 2024。只核公开模型版本线索，不以 initial commit 定整个机构首发，也不把 [2024 技术报告](https://arxiv.org/abs/2401.02954) 当本窗材料。
- Moonshot [官方平台回顾](https://platform.kimi.com/blog/posts/kimi-latest) 标开发平台于 2024-01-31 公测，与 Blog/Changelog 的晚界一致；`moonshot.cn` 近窗 CDX 返回 `[]`，官网研究和 GitHub 不承载该段消费者发布。剩余是取得消费端 Kimi 2023 年 12 月公告、官方历史页或可核首稿，不从当前平台目录给零。
- 智谱 [ChatGLM3-6B 主支](https://huggingface.co/THUDM/chatglm3-6b/commits/main) API 返回 45 条，近窗相邻为 `11-09T14:40:49Z` 与 `12-07T08:56:45Z`；定点补查 [清华 GLM 时间线](https://keg.cs.tsinghua.edu.cn/yuxiao/papers/slides-2023-chatglm-agent.pdf#page=3) 与 [AlignBench](https://github.com/THUDM/AlignBench) 项目主账。AlignBench v1 在前一常规批次同期榜 #335，无本窗独立制品确证，v2 提交在 12-03 BJT，不能回填本窗。待旧 Research 或有日期官方技术原发恢复，才扩出具名材料。
- Baidu [文心一言技术原入口](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/) 核 ERNIE 4.0 10-17 邀请测试，[4.0 技术说明](https://agents.baidu.com/docs/develop/model/ERNIE_bot_4.0/) 标 11-15 更新，[旧版 ERNIE 技术档](https://ai.baidu.com/ai-doc/index/ERNIE-Ultimate) 没有这个自然日期的研究目录，CDX 尝试读超时。千帆表的界不变，不把平台目录作为研究覆盖。需要 2023 原研究日级目录或日期可核的独立论文/技术博文。
- MiniMax [发行人里程碑，印刷 p.202](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212) 核文本 abab5.5 2023-05、Speech-01 2023-11、MoE abab6 2024-01，中文开放平台释例不当作发布时间。没有日期可核的 12-02 研究命中；旧域 `minimax.chat` 近窗档超时，只有可核同期技术或发布历史才能再扩大覆盖。小米 [公报](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 明确 2025-04 才首次介绍小米 MiMo 开源推理模型，和 [MiMo-7B Base](https://huggingface.co/XiaomiMiMo/MiMo-7B-Base) 创建字段一致，只将该具名来源标为历史窗不适用。
- 触发复算：按本窗同期 CS 三栏、已见项目/机构事件及版本信号，没有发现清单内会议新批次、评估套件或推理框架的独立触发。IIA 仅定点归属；AirLLM 工件已核，精确包中不是依靠这些按需项目的新 release 成立。不以未触发声称跨站无变更。
