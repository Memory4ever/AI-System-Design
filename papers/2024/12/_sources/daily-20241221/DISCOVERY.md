# 2024-12-21 Daily｜发现、去重与日期依据

检查：2026-12-02 22:37–22:52（北京时间）；目标固定为北京时间 2024-12-20（UTC 12-19 16:00 至 12-20 16:00，不含右端）。[报告 §2](../../21/README.md#2-来源覆盖)记录每日入口、边界和可恢复缺口。未启动 Weekly 组、Catchup 或旧 Weekly 反推；用户暂停的腾讯混元整源、不可分材料和指定 OpenReview 单项不查询、不寻替代入口；AI for Science 不纳入。

## arXiv 官方原榜和主题入口

[原榜](https://web.archive.org/web/20241220030524id_/https://arxiv.org/list/cs/new)的题头为 `Friday, 20 December 2024`，New/Cross/Replacement 分段分别显示 **442/442、29/29、308/308** 条。这是未去重的 cs 宽页数量，不是主线候选数。本年[原规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)给出美东周四 20:00 的批次；原榜对应北京周五（12-20），以 New 区唯一 ID 配 v1 核对，不拿页面抓取或 `Submitted` 当公开日期。

在该单页三段用下列交叉分类和主题读原榜标题；按 arXiv ID 去重，对进入范围且可能改变设计的命中读完整题摘，并用原榜相关标题补 rnn、分层多模态、数据递归等机制别名。Replacement 只检查具体纠错、撤回、重要修订和可见的新结果信号；不把旧版本、Cross 或宽标题全部排成待办。个别同时有作者正文、目录或代码的条目归一个材料家族，日期歧义只对决定准入的材料定点处理。

| 分类切片 | 查询和停止边界 |
| --- | --- |
| cs.CL、cs.LG、cs.AI | language/foundation model、MoE/routing、long context/KV、reasoning/evaluation/confidence、fine-tuning/data synthesis、preference/distillation、agent/self-correction；核对选入及重要反证。 |
| cs.DC、cs.AR、cs.PL、cs.OS、cs.PF | GPU/DMA/collective、compute–communication overlap、distributed/pipeline/SPMD/MPMD、runtime/serving/memory/scheduling/low precision；看到当前批次末，未扩同机构全年列表。 |
| cs.CV、cs.RO | recurrent video、autoregressive/diffusion/flow、多模态表示与融合、robot policy/forward prediction/inverse dynamics/world models；排除仅换领域或任务的视觉组合。 |
| cs.IR、cs.MA | 仅检 RAG、多模态检索、工具与多智能体控制；推荐、一般多智能体领域应用不视为主线。 |

## 具名取舍和日期边界

| 材料 | 处理依据 |
| --- | --- |
| OpenAI Deliberative Alignment | [官方 RSS](https://openai.com/news/rss.xml) 为 `Fri, 20 Dec 2024 10:00:00 GMT`，对应北京 18:00；[技术正文](https://openai.com/index/deliberative-alignment/)的独立研究证据和 [o1 System Card](https://openai.com/index/openai-o1-system-card/)中已提及的总体缓解方向分开。System Card 的在线稿还明确标出后加的 12-19 日期，不能把现页全文视为 Dec 5 逐字版本。[同家族 arXiv v1](https://arxiv.org/abs/2412.16339v1)提交为 `Fri, 20 Dec 2024 21:00:14 UTC`，不是作者公开时刻，也不是同窗第二件。只讨论防御性总体评价与限制，不复写测试素材或规避过程。 |
| Anthropic Building effective agents | [同期作者站原页回放](https://web.archive.org/web/20241219183148/https://www.anthropic.com/research/building-effective-agents) HTTP 200，`Memento-Datetime: Thu, 19 Dec 2024 18:31:48 GMT`、`X-Archive-Orig-Date: Thu, 19 Dec 2024 18:32:07 GMT`；原页包含架构对照、示例和工具附录，内嵌 `publishedOn=2024-12-19T21:14:00.000Z`。三个原始时钟含义不同，均落北京 12-20，不能把任一当精确首公开时刻。[现页](https://www.anthropic.com/research/building-effective-agents)日期展示仍为 Dec 19；后改工具例子不作为历史证据。 |
| OpenAI Day 11、Day 12 | [Day 11](https://www.youtube.com/watch?v=g_qxoznfa7E)的 `startTimestamp=2024-12-19T17:50:51Z` 落北京 12-20；[12-19 客户端说明](https://help.openai.com/en/articles/9703738-macos-app-release-notes)的增量是 Advanced Voice Mode 可与 Work with Apps 联用并扩大兼容应用，基础读上下文此前已有，IDE 直接编辑是公告中的 2025-03-06 项。首播证实具体接口组合，不证明新的上下文选择或写入机制，故不评分。[Day 12](https://www.youtube.com/watch?v=SKBG1sqdyIU)的 `startTimestamp=2024-12-20T17:50:11Z` 落北京 12-21；o3 预览与该日现场展示的评测不计入此窗。 |
| Google 图算法博客、Gemini Flash Thinking | [图算法官方解读](https://research.google/blog/understanding-transformer-reasoning-capabilities-via-graph-algorithms/)的 local/parallel/search 分类、可达性试验与[五月同论文 v1](https://arxiv.org/pdf/2405.18512v1) §3–4、Fig. 2 重合，未见本次新的实验。 [Gemini API Dec 19 更新](https://ai.google.dev/gemini-api/docs/changelog#12-19-2024)标出 Flash Thinking Experimental；官方该条仅日期粒度，描述可用入口和实验能力，未披露控制变量的机制/技术评估。不开无法改变排除判断的精确时刻请求。 |
| Seed FlowAR、PAR | [官方目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)两个卡片 `PublishDate=1734537600000`（北京时间 12-19 00:00，目录日期字段），链接目标分别是 `2412.15205`、`2412.15119`。现行回填卡片所引 arXiv 日期不证明当日卡片或完整正文已可见；两篇精确 v1 在 12-20 原榜 New 区。将正式正文和项目/目录视为同家族；若取得 12-19 北京日期的同期全文公开原件，才局部重开。 |
| Cal-DPO | [当年 NeurIPS 论文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/cf8b2205e39f81726a8d828ecbe00ad0-Abstract-Conference.html)与 12-20 新仓储稿 `2412.14516v1` 同一作者组、relative + absolute reward calibration 和实验设计；[会议当年会期](https://neurips.cc/Conferences/2024)早于本窗。按同事件去重，不把 arXiv 入库重列为新研究。 |
| ReMoE | [ICLR 公开根记录](https://openreview.net/forum?id=4D0f16Vwc3)的复核记录含 `readers=[everyone]`、`odate=1728008565725`（北京时间 2024-10-04 10:22:45.725）；同一 ReLU routing、可变 token fanout 和稀疏/负载控制，不把 `2412.14711v1` 的十二月入库另计新机制。这里不展开十月窗口。 |
| Vieira | [2024 AAAI 正式论文](https://ojs.aaai.org/index.php/AAAI/article/view/28934)同作者、概率关系和声明式模型插件；[DOI 发布元数据](https://api.crossref.org/works/10.1609/aaai.v38i9.28934)原字段 `published.date-parts=[[2024,3,24]]`。`2412.14515v1` 同核心入库没有独立变化依据，不重新评分。 |
| DreMa | New 区 `2412.14957`。较早的[作者项目提交](https://github.com/leobarcellona/DreamToManipulate/blob/91a4c87daee6d3f213a1b0015e773bf3f7511e26/index.html)与[部署记录](https://api.github.com/repos/leobarcellona/DreamToManipulate/deployments/2043608305)指向同一 12-16 项目，已有同核心题摘、公开展示内容，arXiv 链接仍空；现存 [状态响应](https://api.github.com/repos/leobarcellona/DreamToManipulate/deployments/2043608305/statuses)只给后来的 inactive。不能以项目 commit 或部署请求断言其当时公开了论文正文；[ICLR 根记录](https://openreview.net/forum?id=3RSLW9YSgk)及公开 API 返回挑战，[2025 正式论文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/8f0d446441a938d9de420a8ab8d7fd36-Abstract-Conference.html)不解决更早首公开，列 §5。 |
| Seer | New 区 `2412.15109`。[12-18 16:08:45Z 初始提交](https://github.com/InternRobotics/Seer/blob/6d86b7ab/README.md)只有标题；[12-19 17:43:41Z 实质 README](https://github.com/InternRobotics/Seer/blob/8423bbf2/README.md)已在北京时间 12-20，但 commit 不当公开日期。[ICLR 根记录](https://openreview.net/forum?id=meRCKuUpmc)及公开 API 返回挑战，给定较早会议原稿线索不能用现行仓库+arXiv 排除先出正文，列 §5。 |
| CogAgent 9B | [作者仓的公开提交记录](https://huggingface.co/api/models/zai-org/cogagent-9b-20241220/commits/main?limit=40)显示 12-20 初始/test 与 12-24 `publish`、12-25 `finish` 之间没有明确公开事件；[官方产品原文](https://www.zhipuai.cn/zh/news/76)标 12-30。模型名的日期尾缀和可追溯 commit 不证明模型在本窗公开；不拿它支持当日候选或漏项判断。 |
| MoE 推理优化综述 | [2412.14219v1 题摘](https://arxiv.org/abs/2412.14219v1)提供算法/执行/硬件的既有文献分类，未给新受控对照或约束，排除；与具体稀疏路由和量化方法分开。 |
| Kubernetes 训练实践 | [2412.14701v1](https://arxiv.org/abs/2412.14701v1)梳理 requests、limits、QoS、eviction 和存储内存故障，没有提出新资源调度机制，也没有可迁移的实测临界点。与显存先准入、再排序放置的 Frenzy 分开。 |
| 推荐、领域视觉 | [推荐 Prompt 2412.14454v1](https://arxiv.org/abs/2412.14454v1)的模式依赖推荐数据集，未展示系统通用的 prompt 长度定律；[VehiclePaliGemma](https://arxiv.org/abs/2412.14197v1)是专用车牌任务适配，非跨模态基础机制。 |

## 目录、分页和停点

OpenAI RSS 在此处夹住 Dec 20 项；以 Day 11/12 官方首播补 RSS 未收录的客户端演示并排除跨日。Anthropic 研究入口正向追到确切历史原文，再查 [Dec 21 新闻回放](https://web.archive.org/web/20241221164515/https://www.anthropic.com/news)的同窗临近卡片；新闻列表不是研究目录的全集。Google 用十二月博客、DeepMind 论文日期切片和 Gemini API 指定日期段；Meta 用 Publication p9/p10 及 Blog p13 看到 12-18 至翌年 01-02 的相邻公开项，不作私有发布证明。

Seed 使用英语响应（`x-tt-locale: US`），`publish_year=2024,count=20,page_token=0,order_desc=true`，论文 ArticleType=1 页首为 12-19（上述两项）且后续为 12-08、12-03；博客 ArticleType=2 页首 12-12。夹窗之后停止，不扩老页。Qwen RSS 保存 +0800 原字段；DeepSeek 与百度、Kimi 更新档按相邻日期停。MoonshotAI 与 MiniMax-AI 仅以 GitHub 组织、创建日 2024-12-19..2024-12-21 查询 `per_page=20` 的首组 0，创建记录并非发布全集；MiniMax、智谱的历史目录限制保留在报告 §5。按需组仅在较早投稿或会议公开线索改变首公开判断时定点核原件，不遍历会议或评议列表。
