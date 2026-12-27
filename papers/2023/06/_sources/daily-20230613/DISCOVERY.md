# 2023-06-13 Daily：同期榜与首批准入停点

目标是北京时间 2023-06-12，UTC `[2023-06-11T16:00:00Z,2023-06-12T16:00:00Z)`。本账本由来源发现作者续写；[主稿](../../13/README.md)与三条实证由主协调另写。[首批局部回执](./FIRST_BATCH_REVIEW.md)不验收本来源账本或整日。

## 同期公告

[精确 CS CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230611160000&to=20230612155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&limit=220)返回 94 条 200 捕获，首尾 06-11 16:11:33Z / 06-12 15:37:30Z。[06-12 01:04:36Z 原榜回放](https://web.archive.org/web/20230612010436id_/https://arxiv.org/list/cs/new)的三段是 Mon, 12 Jun 23，New 281 / Cross 49 / Replace 197，按 `dt` 中 `itemN` 和 ID 提取，组内有序 SHA-256 前缀为 `7b3d8f09f2a4fb15` / `b2d9a8fa61fcd206` / `a9da1b737b3a5bc9`。[同窗 DataCite](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-06-11T16%3A00%3A00.000Z+TO+2023-06-12T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)实得 675 个全站首次 DOI 登记，不当成本榜条数或修订覆盖；未用 Catchup。

已补读实际首尾：[06-11 16:11:33Z](https://web.archive.org/web/20230611161133id_/https://arxiv.org/list/cs/new)仍为 Fri 9 Jun，358 / 67 / 209，哈希前缀 `7bfb46f498c4bb58` / `c35f2fe77784aae7` / `eef6ac7fceac3d3f`；[06-12 15:37:30Z](https://web.archive.org/web/20230612153730id_/https://arxiv.org/list/cs/new)已经换到和 01:04:36Z 相同的 Mon 12 Jun 三段与有序 ID。06-11 的抓取在北京 06-12 窗内，但不是当日新批次，不将两榜并入候选池。

## 首批精确题摘

以下都在上述同期 New 段。已读各精确 v1 题摘；榜位证明本次 arXiv 公告，未替可能在先的独立首发作保证。仅为准入接力，不代表已正式入选、评分或读完证据。

| 榜位 / 材料 | 具体增量线索与接续条件 |
| --- | --- |
| #94 [Judging LLM-as-a-judge with MT-Bench and Chatbot Arena v1](https://arxiv.org/abs/2306.05685v1) | 对话评审需分固定指令对照与众包比赛；位置、冗长与理据偏差会颠倒判决。下一步在 v1 查交换答案顺序、独立人类本身一致率、受控与 crowdsourced 分母，不能混用后版、把作者 80% 变成通用人评替代。拟比 `PLATFORM-EVALUATION-SYSTEM`。 |
| #226 [S³ v1](https://arxiv.org/abs/2306.06000v1) | 把按最大长度预留 KV 的容量问题变成输出长度预测与运行时回退，可能改变 batch/admission 选择。下一步核错误预测的内存与重计算处理、等质量与基线内存策略、负载与尾部；不能从较高吞吐推出在分页后端仍同倍率。拟比 Ch46/Ch47/Ch56 的实际 owner。 |
| #38 [BOOT v1](https://arxiv.org/abs/2306.05544v1) | 无真实数据的蒸馏不等不用教师：学习按时刻从教师噪声轨迹预测终态，想省离线合成集。下一步核损失、教师调用总量、边界约束及受测质量/步数条件；另查作者项目页有无更早同版。拟比 `MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| #35 [Instruction Tuned Models are Quick Learners v1](https://arxiv.org/abs/2306.05539v1) | 119 个 SuperNI 任务上比较单/多任务下游少量微调的样本效率，潜在增量是不同预算下是否还需大量下游数据。该 v1 的 05-17 是投稿，不用它覆盖 06-12 原榜；先查同核心作者早稿，再核训练人口、持出、计算及比较是否匹配。拟比 `TRAIN-SFT`，不能仅凭主题收录。 |

## 注册每日来源归口

CDX 下列精确 URL 一律用 `from=20230611160000&to=20230612155959&filter=statuscode:200`，正常空响应不是日级零发布。机构当日快照、目录条目、论文、制品与后补索引分开。

| 来源 | 证据与停点 | 建议回填 §2 |
| --- | --- | --- |
| SRC-OPENAI | 复算 [RSS](https://openai.com/news/rss.xml) 1,481 条，窗内 0；相邻 06-01 07:00Z / 06-13 07:00Z。旧 `openai.com/research` 精确键 200 空，[函数调用原件](https://openai.com/index/function-calling-and-other-api-updates/)标 06-13。 | 已检查；限 RSS 和该旧档键。 |
| SRC-ANTHROPIC | [窗内 06-11 22:02:40Z Research](https://web.archive.org/web/20230611220240id_/https://www.anthropic.com/research)是精确 Research 键唯一 200，最新具日内容 05-24；[旧 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)相邻 05-24 和 06-13。 | 已检查；限实际目录，不承诺全站。 |
| SRC-GOOGLE-AI | [Research Blog 月档](https://research.google/blog/2023/06/)在 06-09/13 间无卡；[DeepMind 06-12 原帖](https://deepmind.google/blog/muzero-alphazero-and-alphadev-optimizing-computer-systems/)是对既有工作回顾，未见单列的新机制。[Google Publications](https://research.google/pubs/) 和 [DeepMind Publications](https://deepmind.google/research/publications/)现行可读，但目标窗内 Google 旧目录、旧 JSON 资源及 DeepMind Blog 带/不带 `www` 的精确键为空。 | 受阻；博客已取实际边界，研究目录待同期日级索引或具名原件。 |
| SRC-META-AI | 读 [08:03:05Z](https://web.archive.org/web/20230612080305id_/https://ai.facebook.com/research/)和 [11:26:17Z](https://web.archive.org/web/20230612112617id_/https://ai.facebook.com/research/)两份旧 Research，分别 6 个可提取 publication 路径，没有 2023-06-12 具日首发目录。[11:26:27Z Blog](https://web.archive.org/web/20230612112627id_/https://ai.facebook.com/blog/)列 17 个 Blog/publication 路径，可解析的 2023 年日期为 05-18、05-22，分页 `?page=2` 的本窗精确 CDX 200 空；旧 Publications 根键也空。[06-12 Wake Word 卡](https://ai.meta.com/research/publications/handling-the-alignment-forwake-word-detection-a-comparison-between-alignment-based-alignment-free-and-hybrid-approaches/)匹配同题、同作者与任务设定的[二月作者稿](https://arxiv.org/abs/2302.08950v1)；[DataCite](https://api.datacite.org/dois/10.48550/arXiv.2302.08950)首登 02-20 01:53:46Z，v3 更新 06-08 00:20:54Z，也在窗前。本站卡只做旧族去重，不能证明声学对照是新基础模型或 Serving 机制。 | 受阻；具名卡已处置，历史档仍待可核日界或具名技术稿。 |
| SRC-QWEN | [Qwen 年表](https://qwenlm.github.io/blog/qwen/)开源 7B 记 08-03；旧博客根精确档为空，另见下方作者仓同窗验证。 | 受阻；只说明公开模型线和当前分支的局部取证。 |
| SRC-DEEPSEEK | [主站](https://www.deepseek.com/)可读但无窗口历史日筛，旧主站精确档为空；已验证 DeepSeek-Coder 作者仓当前分支同窗。 | 受阻；需同期索引或具名作者原件。 |
| SRC-MOONSHOT | [Kimi 平台 Blog](https://platform.kimi.com/blog)现代入口未给历史日级终点，精确旧档为空；下方 Kimi-K2 查询只作局部检验。 | 受阻；需同期索引或具名原件。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，主站、备用和聚合入口均未访问。 | 受阻；仅明确解除暂停并授权本窗时重开。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)现代条目页没有同窗档，精确 CDX 200 空；下方 ChatGLM-6B 日期过滤可读。 | 受阻；需同期技术目录或已公开制品原件。 |
| SRC-BYTEDANCE-SEED | 英文 locale 的 [论文首批](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)及 [offset 10](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=10&count=10&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)实列 10+1、`total=11`、末页无 token；`PublishDate` 近界是北京 05-25 / 06-13，不当论文首公开。英文技术博客同年 `total=0`。[旧原件](https://web.archive.org/web/20261114051229id_/https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)仍 `total=12`、`has_more=false`、实列同序 11 个 ID。 | 受阻；等第十二条身份及其同期公开证据，不再试同一空 token。 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)现行入口未提供 2023 日筛，精确窗旧档为空；作者仓日期范围见下。 | 受阻；需可裁日旧档或作者发布原件。 |
| SRC-XIAOMI-MIMO | [发行人一季报](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)与[首代作者稿](https://arxiv.org/abs/2505.07608v1)均指 2025 模型线；不外推其他历史小米 AI。 | 不适用；仅 MiMo 模型线。 |
| SRC-MINIMAX | [官方技术博客](https://www.minimax.io/blog)现行无同期首发索引，精确旧档为空；MiniMax-01 下列检查限制在当前分支。[发行人回顾](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=212)的 2023-06 Talkie 只是月份和产品身份。 | 受阻；需带明确日界的研究原件，不能从月份倒推。 |
| SRC-ARXIV | 本账本同期公告段已补齐窗内换榜和末尾对照；三个主稿证据有局部回执。 | 未完成；仅继续已识别的相关主题、Cross 早稿、Replace 实质变化，不取宽表为队列。 |

作者仓统一复演：对六仓 REST `/commits?since=2023-06-11T16:00:00Z&until=2023-06-12T15:59:59Z&per_page=100` 均遇 HTTP 403 限流，**未**把错误当空。改走可公开访问的 HTML 提交页 [Qwen](https://github.com/QwenLM/Qwen/commits/main/?since=2023-06-11T16%3A00%3A00Z&until=2023-06-12T15%3A59%3A59Z)、[DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-06-11T16%3A00%3A00Z&until=2023-06-12T15%3A59%3A59Z)、[Kimi-K2](https://github.com/MoonshotAI/Kimi-K2/commits/main/?since=2023-06-11T16%3A00%3A00Z&until=2023-06-12T15%3A59%3A59Z)、[ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B/commits/main/?since=2023-06-11T16%3A00%3A00Z&until=2023-06-12T15%3A59%3A59Z)、[ERNIE](https://github.com/PaddlePaddle/ERNIE/commits/main/?since=2023-06-11T16%3A00%3A00Z&until=2023-06-12T15%3A59%3A59Z)、[MiniMax-01](https://github.com/MiniMax-AI/MiniMax-01/commits/main/?since=2023-06-11T16%3A00%3A00Z&until=2023-06-12T15%3A59%3A59Z)。六份均 HTTP 200；内嵌 `commitsRefRoute` 回显 UTC 过滤、存在当前分支头，`commitGroups=[]` 且无下一页（ERNIE 为 null 分页）。只作当前 `main` 的提交历史切片，不等同期发布。

续查只处理主稿 §5 的 #35 具名早稿、主线主题与具名 Cross/Replace、需要新原件的机构缺口；不要重跑上表已有效的空切片。未访问暂停来源；不展开范围外或受限内容。

## 具名主题与确版止点

- 两份同期综合榜的 527 个原始 ID 只用于已登记分类的模型/语言、适配、评价、内存、生成条件、图文理解和具身主题发现。#35 的定点早稿已通过，#115/#171 与第一轮新增六项在[正文](../../13/README.md#4-证据与知识整合)，作者追加确认 #111 的条件 vocoder 和 #117 的内部干预，不为邻号逐条开卷。#26 [FACTIFY3M v1](https://arxiv.org/abs/2306.05523v1)新增的是按特定数据集制配的核验与问答，材料仅提供标注型评估线索，不证明独立真实来源核验或可迁移读口；不扩大到非本项目活动。#240 [SNeL v1 §3](https://arxiv.org/html/2306.06036v1#S3)实见语法和 operator precedence，但演示不解决神经观察本身的正确性，不作 Ch78 结构权限增量。#242 [DYGR v1](https://arxiv.org/abs/2306.06041v1)的主要取舍是科学场景图恢复与采样频率，不改通用世界模型的行动接口；#20 的主线不展开。范围例 #8/#75/#142/#326 分别为金融、医学或行业应用。
- 六个登记 Replace 的上下版从精确 `/pdf/<id>v<N>` 实取。#356 [v1](https://arxiv.org/pdf/2205.06733v1)→[v2](https://arxiv.org/html/2205.06733v2#A5)采用新增下游消融，不重算 v1 的 DROP/InfoTabs 总结果；#421 [v2](https://arxiv.org/pdf/2301.11660v2#page=10)→[v3](https://arxiv.org/html/2301.11660v3)两版 11 页，CLINC、小模型适配参数和 ZeRO-2 条件已经有，v3 重排正文与基线解释，没有新增独立域测试，不用后面 v4。
- #464 [v2](https://arxiv.org/pdf/2305.04835v2)→[v3](https://arxiv.org/pdf/2305.04835v3)两个 24 页稿，修正不可靠的模型参数量身份，明确保留学习率、batch 与 beam 复现条件；核心组合任务和数表无新增，不能以此前 175B 假设推出跨模型规模因果。保留纠错供独核，不收整个旧方法。
- #485 [COMCAT v1](https://arxiv.org/pdf/2305.17235v1)→[v2](https://arxiv.org/pdf/2305.17235v2)两个 12 页稿只见标题、首段重复标题、版本页眉替换；关键压缩结果无新近似。#487 [v1](https://arxiv.org/pdf/2305.18170v1)→[v2](https://arxiv.org/pdf/2305.18170v2)两个 7 页稿只见引用标题、断行和版本字段改变；没有重置数字推理的样本构建或预算。#503 [v1](https://arxiv.org/pdf/2306.03378v1)→[v2](https://arxiv.org/pdf/2306.03378v2)两个 11 页稿唯一文本差为版号/日期水印；不声明全部附件相同。其余相关题摘与分层排除待非作者核本窗停止范围，发现具名反例才定点补，不关闭未核线索。
