# 2024-02-06 Daily：来源与筛选

执行起点：2026-12-03 13:10 +08:00。来源窗：北京时间 2024-02-05（UTC 2024-02-04 16:00 起，至 02-05 16:00 前）。只有当日所有者写本目录与当日 README；未写共享 Books。以下首批供非作者准入校准，不是全日候选定稿或语义验收。

## 官方公告原件

- [02-05 全 CS 公告快照](https://web.archive.org/web/20240205020241id_/https://arxiv.org/list/cs/new) 实取 HTTP 200、1,285,906 bytes；[CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240205010000&to=20240205155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&output=json) 对应 digest `4HAZE6TPRQKIQFDYP5CZYH4MSICY5SBT`，下载 SHA-256 `528ea8a3d508134fdc68107b8ca42ca6807e604a75e98e85c57ac287baf69016`。页面明示 `announced Mon, 5 Feb 24`，收件段 Thu 1–Fri 2；页首及页尾都为 1–674、单页配置 2,000。解析得 New 371（#1–371）、Cross 50（#372–421）、Replace 253（#422–674）。这是榜条数，不是候选数。
- [当时公告日程说明](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51) 周日 20:00 ET 名义发布对应北京时间周一 09:00；抓取时刻只界定回放，不冒充实际公告时刻。首公开需要独立检查具体家族是否已有更早同核心全文；Replace 段需核精确版本和实质修订，不能直接沿用 v1 归属。
- 结构化解析三个 h3/dl，按注册表 12 分类的主次分类交集，以主题词和同义词定位条目，再按题摘语义筛选。覆盖长上下文/固定状态/Transformer、Tokenizer/量化/稀疏/parallel/kernel、模型数据与后训练、语义缓存/RAG/Agent、扩散/多模态/World Model/具身。宽列表只作标题补检，不逐项关闭；不使用 Catchup。混元及其不可拆分材料不查；AI for Science 及双用、有害攻击不入选。

## 第一批校准对象

| 身份（全 CS 榜号） | 首批处置 | 理由 |
| --- | --- | --- |
| [Repeat After Me](https://arxiv.org/abs/2402.01032v1) #80 | 拟入选，深入 | 固定状态的内存优势不蕴含按需精确访问任意旧 token；全文拟核随机字符串复制的下界、构造上界及预训练模型结果各自的假设。主 owner `MODEL-LONG-CONTEXT`。 |
| [Getting the most out of your tokenizer](https://arxiv.org/abs/2402.01035v1) #82 | 拟入选，深入 | 复用词表通常避免重训；原文改变预切分、词表与数据并测量训练/生成因素及词表切换，拟核压缩率与 vocab logits 的资源取舍和适应训练预算。主 owner `MODEL-TOKENIZER`。 |
| [Efficient Prompt Caching via Embedding Similarity](https://arxiv.org/abs/2402.01173v1) #153 | 拟入选，至少标准 | 通用语义近邻不等于可复用同一答案；原文用答案复用任务监督调 embedding，把命中质量与缓存成本绑定。只审单轮 QA，不混同前缀 KV 缓存。 |
| [TravelPlanner](https://arxiv.org/abs/2402.01622v1) #369 | 拟入选，至少标准；项目/会议公示先核 | 明确区分搜集事实和跨天约束联合满足；局部满足或看似可行的行程不是端到端成功，拟核工具与完整信息模式、指标口径和模拟环境限制。 |
| [HR-MultiWOZ](https://arxiv.org/abs/2402.01018v1) #73 | 代表排除，完整榜摘要 | 领域新数据和生成流程，未见控制对照下改变通用 Agent 执行或评价边界的增量。 |
| [Multi-Agent Conversational Recommender System](https://arxiv.org/abs/2402.01135v1) #133 | 代表排除，完整榜摘要 | 窄推荐任务的多角色生成选择及反思组合；作者报告主要是用户模拟下对直接 prompting 的结果，尚未提出可区分架构贡献的新机制或反例。 |
| [Continual Learning for LLMs: A Survey](https://arxiv.org/abs/2402.01364v1) #245 | 代表排除，完整榜摘要 | 重组持续预训练、指令和对齐的分类及挑战，摘要未揭示新可验证机制或能反驳已有结论的证据。 |
| `2402.01369` #248 | 安全范围排除 | 标题足以确定为对生成系统的定向攻击，本任务不展开可操作攻击内容；仅保留身份和边界。 |

原件摘要首阅另见 #15、#54、#79、#109、#166、#236、#343、#362、#367。不因首批校准而关闭这些条目。机构日查、实际触发、Replace 精确版本和其他发现尚在推进。

## 定点日期交叉核对

- #362 Nomic Embed：作者 [02-01 官方发布](https://www.nomic.ai/news/nomic-embed-text-v1)同时明示开放技术报告，[链接指向同题同作者、同 8192 上下文与训练开放设计的正文](https://static.nomic.ai/reports/2024_Nomic_Embed_Text_Technical_Report.pdf)。arXiv New 是后续归档，首公开不计入本窗；未改既有报告归属。
- #369 TravelPlanner：[仓库首次创建字段](https://api.github.com/repos/OSU-NLP-Group/TravelPlanner)是 01-01，但不是论文公开字段。[02-02 16:13:01 UTC 提交](https://github.com/OSU-NLP-Group/TravelPlanner/blob/4d668f33431aaae688b9a6162561f464b8356f70/README.md)已有同题 benchmark、数据和工具，Paper 链接仍空；[02-05 变更序列](https://api.github.com/repos/OSU-NLP-Group/TravelPlanner/commits?until=2024-02-05T15:59:59Z&per_page=12)有按窗 README 更新。需核项目网页历史和 OpenReview 精确提交的公开版本；当时的代码发布不自动证明论文全文已公开。OpenReview 网页要求浏览器验证，API2 为 HTTP 403，已知 PDF 是会议材料，不单独用作历史公开日志。
- #79 CodeAct：02-02 项目发布存在定位线索，尚未用作者首次公开网页／同核心正文完成绑定。不能用第三方项目镜像日期提前或用榜日期覆盖。
- Qwen1.5：[中文首发说明](https://qwenlm.github.io/zh/blog/qwen1.5/)与[英文说明](https://qwenlm.github.io/blog/qwen1.5/)均显示 02-04，当前页面内容已提到后续的 MoE 等变更，不能把可见全文当 02-04 历史快照。旧仓库现重定向 Qwen3，但 [仓库 API](https://api.github.com/repos/QwenLM/Qwen1.5)创建字段为 02-05 05:45:08 UTC，02-05 本窗 [README 快照](https://github.com/QwenLM/Qwen3/blob/221b62ae9fbd36559a0f8408144f419ba27fa0bf/README.md)可定点查发布原话，HF [7B 的提交历史](https://huggingface.co/api/models/Qwen/Qwen1.5-7B/commits/main)有更早准备提交，不能等同公开可下载。需区分新闻、公开代码及权重 release，不合并日期。
- Google DeepMind 的 [Self-Discover](https://deepmind.google/research/publications/64816/)官方目录为 02-06，非本窗；留下一自然日重新核原件，不在本日定结论。

## 证据定位预检

以下只记录精确版本、原文支持边界和邻接处；尚无非作者校准，不作最终审阅或 Books 采用声明。

- [2402.01032v1](https://arxiv.org/html/2402.01032v1#S2)：Cor. 2.5 与 Thm. 2.7 比的是均匀随机输入、整串精确复制；在截点之后只剩有限状态时，最多有状态数那么多不同的原串能被无歧义恢复。两层 Attention 的构造仍读取随序列增长的历史。§3 的合成 Mamba/Transformer 约 160M，LSTM 约 40M（作者训练限制）；§4 原文明确 Pythia/Mamba 同用 Pile 与同 tokenizer；它们是不同预训练模型，并非训练和服务预算配平。现 [Ch22 容量合同](../../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已有有限精度与最坏精确访问边界；待非作者核对原证与正文，不据此改书。
- [2402.01035v1](https://arxiv.org/html/2402.01035v1#S3)：Table 2 的 Identity 在 32k 下压得更短、代码生成却更差；Fig. 6 同 32k、1.5B、同系列任务，约 50B 观测到所试切换方案追平，5B 有反侧。不是任意域的 token 门槛。先比较 [Ch11 的 V 与 T](../../../../../books/part-02-model/11-tokenizer.md#vocabulary-与序列长度的系统权衡)和实际迁移论点，核正文是否已承载预算反侧。
- [2402.01173v1](https://arxiv.org/html/2402.01173v1#S4)：§4.1 的自然问题近邻集先由 GPT-4 标对，再按原 embedding 排序选交错标签，使基线接近随机是构造特性；§4.2 的 0.81 是其验证分布的 AUC；§4.3 是模拟效率，不是 GPU/SLO 测量。现 [Ch76 语义 Cache 工作点](../../../../../books/part-07-agent/76-rag.md#语义-cache-的发布标准必须绑定工作点而不是只看排序分数)区分排序、阈值、错误复用；不把相似性升级为无需授权/时效复核的生产合同。HTML 自生成内页日期与版本戳不一致，以顶部明确 v1、官方历史公告和必要精确 PDF 为准。
- [2402.01622v1](https://arxiv.org/html/2402.01622v1#S5)：Tables 3–5 的完整计划通过和部分约束通过不是同一指标；GPT-4-Turbo 两阶段不足不能只归因于检索，sole-planning 提供与参考方案关联的信息后仍有联合约束失败。与 [Ch79 局部 Replan 的约束回归](../../../../../books/part-07-agent/79-planning.md#局部-replan-后必须回归全部已接受约束)比对，先闭公开事件归属。

## 机构切片接续

02-06 的当前对话接任作者。三项已按[非作者首批回执](INDEPENDENT_FIRST.md)审到报告 §3–4，后续分组及工程合入另交[补充准入](AUTHOR_SUPPLEMENT_ADMISSION.md)；以下仅记录本窗机构检查及尚缺材料。

- **OpenAI。** 官方 [RSS](https://openai.com/news/rss.xml)当前实取 1,441 条日期，逐项按原时区转北京，02-05 为 0。01-25 模型/API 原文窗外。C2PA [RFI](https://openai.com/global-affairs/response-to-nist-executive-order-on-ai/)的 02-02 为提交日，文中追述 01-15 发布计划；[5 月回顾](https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online/)只确认当年较早有实际部署，[帮助条目](https://help.openai.com/en/articles/8912793-c2pa-in-dall-e-3)现已跳转至新版一般溯源说明。不据帮助更新、社区讨论或计划认 02-05 部署；仅在取得本窗第一方部署公告或可定日前后版样本时定点重开。
- **Anthropic。** [Research UTC 05:00:27](https://web.archive.org/web/20240205050027id_/https://www.anthropic.com/research)、[10:50:42](https://web.archive.org/web/20240205105042id_/https://www.anthropic.com/research)和[末界后 17:24:20](https://web.archive.org/web/20240205172420id_/https://www.anthropic.com/research)均实见 32 个日期卡；[News 前](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)和[后](https://web.archive.org/web/20240208221243id_/https://www.anthropic.com/news)均 63。五档均首卡 01-14，无 02-05 发布卡或下一页；只约束可读同期列表。
- **Google／DeepMind 与 Meta。** Google [Research Blog 二月归档](https://research.google/blog/2024/02/)公开日期从 02-02 跳至 02-06；[Pubs 02-02](https://web.archive.org/web/20240202191750id_/https://research.google/pubs/)与 [02-06](https://web.archive.org/web/20240206171745id_/https://research.google/pubs/)各 15 个详情链接、集合相同，缺本窗日级页序。DeepMind [回溯选集](https://deepmind.google/research/publications/page/6/)同样在 02-02／02-06 间跳过；[Self-Discover](https://deepmind.google/research/publications/64816/)的卡不能算本窗。Meta [本窗 08:25:26 UTC Research](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/)只有 6 个策展 publications 详情入口，没有完整逐日列表；N82 以原榜联署论文一次计入，V-JEPA 官方发布在 02-15。恢复条件分别为同期完整页序/日级索引或具名原件，而非现代目录空页。
- **Qwen / DeepSeek。** Qwen 官方 [RSS](https://qwenlm.github.io/blog/index.xml)实取 44 个日期，转北京当日 0，不与制品相混。Qwen1.5 固定 02-05 发布 README 及 14B-Chat card 同窗各有独立版本身份；[固定 HF 树](https://huggingface.co/api/models/Qwen/Qwen1.5-14B-Chat/tree/758e952bcae8b90a521ca193c291e3fadb2b3ef1)实见 8 个 safetensors 分片、索引和 tokenizer，仅提议制品/接口准入。DeepSeek-LLM、MoE、Coder 按官方 main 查 UTC 02-04 16:00:00 至 02-05 15:59:59 的 commits（每页 100）均 HTTP 200 空数组。DeepSeekMath [仓库](https://github.com/deepseek-ai/DeepSeek-Math)创建在本窗，但[首 Git 提交](https://github.com/deepseek-ai/DeepSeek-Math/commit/21cc5c6701a708a11cee0af8b1fe884e3294dc7a) 02-06 02:27:40 UTC、[论文 v1](https://arxiv.org/abs/2402.03300v1) 02-05 18:55:32 UTC 提交，都越出本窗。[HF 固定修订树](https://huggingface.co/api/models/deepseek-ai/deepseek-math-7b-base/tree/930b4fdf6dd1377f85cec71a3b87ca8730194add) 02-05 15:36:35 UTC 已有两片权重和卡，卡的 Paper 指占位，官方 HF 页面精确 CDX 02-04～07 未返有效档；固定树确认资产内容，不确认当时项目可公开下载。仅收到本窗官方公开公告、可重放的公众清单或外部当窗读到同分片的第一方记录才重新判资产归属；不把论文提早到本窗。
- **Kimi、智谱、百度、MiniMax。** 当前 Kimi [回溯](https://platform.kimi.com/blog/posts/kimi-latest)称公测始于 01-31，[日志](https://platform.kimi.com/blog/posts/changelog)最早 04-30，最近当年平台索引 02-15；两者不代 02-05 技术目录。ChatGLM3 官方 main 同窗三条提交只形成一宗已合入 [#823](https://api.github.com/repos/zai-org/ChatGLM3/pulls/823)，单独交准入；智谱 Research 最近索引 2026-06，不能作为历史覆盖。百度 ERNIE develop 同窗查询 HTTP 200 空数组，[02-06 旧页](https://web.archive.org/web/20240206131547id_/https://yiyan.baidu.com/)读到产品 HTML、无技术列表；MiniMax [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)及 [Agent](https://code.minimax.io/docs/techblog)现代入口不含本窗目录，旧中文 Blog 最近索引 2026-06-03。各自需要当窗可定日技术目录、具名公开合入或可访问正文重开；不作机构零发布结论。
- **Seed。** [2024 发布列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=false)，`Accept: application/json`、`x-tt-locale: US`／`CN`，使用 `next_page_token` 到 `has_more=false`。论文 US 18/17/12，CN 0/0/0（各声明 52）；博客 US 1/1（声明 31），CN 0/2/0（声明 43）。转北京后的实返中 02-05 为 0；差数是真缺口，不作零发布，N343 自原榜与项目原件另校准且只计一次。需未返官方实体、日级清单或具名稿重开。混元继续暂停。

## N369 公开归属单件保留

[作者项目的合法回放](https://web.archive.org/web/20240205015653id_/https://osu-nlp-group.github.io/TravelPlanner/) UTC 02-05 01:56:53，HTTP 200、35,465 bytes，SHA-256 `bdce94d2dd7582d3216098f7d0fefd6fe2eaf6a2fd1a1137f6da8c2e68e431b7`；精确路径 CDX 01-11～02-05 只返该档（digest `37HIYGNHBDDD2UQ6IVF5JA7XWFMLDDR4`）。页面实际有作者、摘要、数据说明和 leaderboard，Paper/arXiv 两个可见按钮 `href=""`，不是更早论文正文证据。同日 UTC 02:16:08 的[项目 README](https://github.com/OSU-NLP-Group/TravelPlanner/blob/73b72313fc8fcc7e06bde653c190730666b6ceeb/README.md)才在所检 README 序列中把 Paper 指向 arXiv PDF。项目、数据与论文三个事件分开；即便本窗网页没挂正文，也不能排除独立回执中的 `kirH8xw6YA` 同作者早稿。不绕验证，不用后来会议 PDF 替代公众可见性；只在取得正文可合法访问且公开可定日的旧稿或作者版本日志时，比较同核心贡献及 v1 的实质差额。当前保留在 §5，非其它项的阻塞。
