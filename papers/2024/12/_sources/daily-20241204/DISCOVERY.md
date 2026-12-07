# 2024-12-04 Daily：发现记录

本窗为北京 2024-12-03 一个自然日（UTC 12-02 16:00 起至 12-03 16:00 前）；本轮核查于 2026-12-02 晚执行。与任一日的候选或 Weekly 不互相推定。用户暂停腾讯混元、不可分材料及指定的 OpenReview 记录：未打开、未查询其题名、原件、镜像或替代入口。AI for Science 应用研究不进入当前筛选。

## arXiv 日期、范围和停止点

- [回放原始 HTML](https://web.archive.org/web/20241203042901id_/https://arxiv.org/list/cs/new) 的原始 URL 是 `https://arxiv.org/list/cs/new`，HTTP 200，`Memento-Datetime = Tue, 03 Dec 2024 04:29:01 GMT`，`X-Archive-Orig-Date = Tue, 03 Dec 2024 04:29:02 GMT`，正文页眉 `Showing new listings for Tuesday, 3 December 2024`；回放字节 SHA256 `afc50a69ae7bffd9ed68598b6a22a63788c159d1677938ee569f907bdb15f5c2`。按[同期官方规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)，美东 12-02 周一晚的公告属于北京时间 12-03。日期来自原列表及同期排程，不使用逐篇 submission 日期，或把回放时间当作首发时间。
- 完整宽榜 1,485 个原始展示项，不是模型系统命中数：`New 911/911` 条目 1–911（2412.00011 → 2412.01827），`Cross 80/80` 912–991（2411.19857 → 2412.01806），`Replacement 494/494` 992–1485（1611.06487 → 2411.19421）。页上限 2,000；末段和底部总数一致，无下一页。
- 从 `list-subjects` 同时检查主分类与跨列：CL/LG/AI 的 LLM architecture / attention / reasoning / optimization / evaluation；DC/AR/PL/OS/PF 的 sequence parallelism、kernel、低精度、缓存、推理运行时和性能；CV/RO 的 vision-language、生成范式、world models、policy/控制闭环；IR/MA 的排序、检索、agent 多步与协同。标题浏览和手工主题/同义表达补检合并，按 arXiv ID 去重；在主题范围内用完整题摘判贡献，而不是用关键词准入，未扩成全部新发、全部 Cross 或全部 Replacement 的逐项审阅。正文有多版本现存时固定 v1，现行摘要页只看身份和明显撤回/纠错/修订说明，不用最新标题替换历史证据。
- Replacement 的用量只到实际变化线索；代表复核入口 [CoMERA v2](https://arxiv.org/abs/2405.14377v2)、[SpecExec v3](https://arxiv.org/abs/2406.02532v3)、[Masked Generative Priors v4](https://arxiv.org/abs/2410.07836v4)、[DistRL v4](https://arxiv.org/abs/2410.14803v4)、[Scaling Laws for Precision v2](https://arxiv.org/abs/2411.04330v2) 在当天对应 #1132/#1148/#1274/#1288/#1313；档中的标记为 replaced，CoMERA 录有接受、DistRL 录有页数/附录。可见记录未指明改变本项目结论的具体新增、纠错或撤回，不因此把它们算作当天新论文或为每次版本号变化读新旧全文。已知带明确风险/反侧的入选 [00357v1](https://arxiv.org/html/2412.00357v1) 做防御限定深入，证据见正文。
- 首批准入和后半页主题补检所得第二批分开交非作者校准。正文逐项保留候选和证据，不在发现档重复整表。代表性排除（编号均在本窗 New；题目含通用机制词不等具备系统增量）：

| 身份 | 范围和贡献判断 |
| --- | --- |
| [2412.00085v1](https://arxiv.org/abs/2412.00085v1) Rolling Bearing Fault Diagnosis | 摘要的 FFT 振动谱、SHViT 与通道/空间注意力只支持轴承诊断准确度应用，未改变基础模型的通用计算或训练取舍。 |
| [2412.00098v1](https://arxiv.org/abs/2412.00098v1) Fine-Tuning LLMs for Scientific Text Classification | WoS 上比较 BERT、SciBERT、BioBERT、BlueBERT，观察特定语料分类，不增加可转移的适配机制；不以该应用引入暂缓方向。 |
| [2412.00539v1](https://arxiv.org/abs/2412.00539v1) TextClass Benchmark | 社科文本首循环 Elo 排名；设想滚动替换题集不等实证解决人口变化/等值链接或评价尺度混杂。 |
| [2412.01078v1](https://arxiv.org/abs/2412.01078v1) KE-Omni / Ke-SpeechChat | 题摘聚焦双语合成对话数量和所训模型；不能单由 60,000 小时及模型发布认定形成新架构、可隔离的 scaling 因果或真实交互时延边界。 |
| [2412.01523v1](https://arxiv.org/html/2412.01523v1) 的“heterogeneity” | 不把标题读成异构硬件训练。作者 §6 比的是相同 A100 拓扑上数据长度的异质性；这是入选而非排除，列为题摘误读反例。 |

## 定点归并与窗外归属

- **FullStack Bench**：[Seed 单篇](https://seed.bytedance.com/en/public_papers/fullstack-bench-evaluating-llms-as-full-stack-coders) 标 2024-12-03，目录 `ArticleMeta.ID=149, PublishDate=1733155200000`（UTC 12-02 16:00，北京 12-03），`ExternalLinks` 指向精确论文 [2412.00535](https://arxiv.org/abs/2412.00535)。论文 v1 出现在 arXiv 当窗 New #284，档题名为单数 Coder；当前 Seed 页面和新版题名为 Coders。v1 提交 2024-11-30 16:58:42 UTC，不能当公开。 [作者 dataset API](https://huggingface.co/api/datasets/ByteDance/FullStackBench)创建 11-25T16:42:39Z，而[提交 API](https://huggingface.co/api/datasets/ByteDance/FullStackBench/commits/main)初始提交只有 license，12-01 有数据提交；[12-02 12:45:11Z card](https://huggingface.co/datasets/ByteDance/FullStackBench/blob/82db34aa80cbf5383942319c9dc933378b056aa4/README.md) 已含样例/汇总图链接、执行器和运行说明，但引文栏空，不是带实验方法及评价正文的同核心论文稿，当前可访问历史 commit 也不独证当时的公开可见性。[12-03 12:10:57Z card](https://huggingface.co/datasets/ByteDance/FullStackBench/blob/308d698bd529b58aeb60a9a0a80eb14e3b3b38eb/README.md) 加 arXiv bibtex；同日两次 dataset 上传记为实现支撑线索，不单凭上传标签定重要 artifact 版本事件。先分开论文正文、数据仓库和技术执行器，再只计一篇 v1 论文家族。 [隔日 arXiv 原档](https://web.archive.org/web/20241204025617id_/https://arxiv.org/list/cs/new) #648 的 replacement 链到 v2，确认 12-03T16:55:24Z 是 v2 提交，v2 公开属于北京 12-04；本日用 v1。
- **Open-Sora Plan**：官方 [v1.3.0 release](https://api.github.com/repos/PKU-YuanGroup/Open-Sora-Plan/releases/tags/v1.3.0) 的 `published_at` 为 2024-10-15T18:03:38Z（北京 10-16），而 [v1.3.1 release](https://api.github.com/repos/PKU-YuanGroup/Open-Sora-Plan/releases/tags/v1.3.1) 为 10-22T11:20:59Z。本窗 [论文 v1](https://arxiv.org/html/2412.00131v1) #77 的新增是对已存在项目提供可核的时空布局对照、重建与低分辨率墙钟边界，不把已先公开的代码/权重变成本日模型首发。
- **LMAct**：arXiv New #730 与 [DeepMind 作者仓库](https://github.com/google-deepmind/lm_act) 指向同研究；仓库描述 ICML 2025 与后加模型，不替代本日 v1。没有为其扫描会议投稿或审稿记录。
- **Anthropic**：[原始 News 回放](https://web.archive.org/web/20241204032124id_/https://www.anthropic.com/news) 同一序列里的 `slug = trainium2-and-distillation`、`publishedOn = 2024-12-03T19:40:00.000Z`（北京 12-04 03:40）；在此前最近一篇是 `styles` 的 11-26T16:00Z。不把网站简标 Dec 3 或回放日期当作北京时间依据。

## 机构补检与是否需要恢复

- [OpenAI RSS](https://openai.com/news/rss.xml)解析所有有 `pubDate` 项为北京时间，收束点 11-21 18:30 → 12-04 18:00；[Qwen RSS](https://qwenlm.github.io/blog/index.xml)原时区 +0800，邻项 11-28 00:00:03 → 12-25 00:00:03。这两条时间段都无本窗 item，不等公司全部研究渠道。
- [DeepMind 历史博客](https://web.archive.org/web/20241203080323id_/https://deepmind.google/discover/blog/) 对含 time 标签的可见研究卡片及 [publication 页 3](https://deepmind.google/research/publications/page/3/) 的 04 December → 26 November 间隙做检查；[Google Research blog](https://web.archive.org/web/20241202004737id_/https://research.google/blog/)当期首屏最近 11-25，论文页面按年度，不支持按日停点。以 `site:deepmind.google` / `site:research.google` 配 December 3, 2024、foundation/model training/inference/multimodal 定点补检；后者没有跨窗原始日记录。Meta [global_search 第 11 页](https://ai.meta.com/global_search/?page=11)实际日期包括 Dec 12/11/10/09、Nov 20，可读范围跨窗，未将其后 FAIR 发布搬回。
- DeepSeek API 日志 09-05 → 12-10；Moonshot 旧站缓存的 `<h2>` 含 2024年12月2日 和上一个 11月4日，现版只提供月级日期。各自 GitHub 组织日期包络（2024-12-02..04，`per_page=100`）的 `total_count=0`、`incomplete_results=false` 只限建仓，不能替代发布历史。
- Seed [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true) 和 [博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true) 都附 `x-tt-locale: US`；论文条目嵌套在 `sub_article_list[].ArticleMeta`，首批 19，BJT 12-19/12-08/12-03/11-26 至 10-03；严格落窗只有上述 ID 149，页尾早于窗口不扩扫。博客首批 2：12-12、10-11，页 20 无条目；`has_more/next_page_token` 不为额外历史证据。
- 百度官方千帆日志实际定位正文 `<h2>2024年12月</h2>` 至下一月节前，日序 31、30、26、19、13、12、10、9、5、4，无 3；另查技术博客和 `site:ernie.baidu.com` / `site:ai.baidu.com` 加该日及模型主题，没有可用新发布。小米 MiMo 仅按官方 model 家族成立时间判断历史不适用。
- 智谱已核 [技术公告](https://www.zhipuai.cn/en/news?tab=2) 2024/12/30、11/28、11/07，现行 Research 和 release notes 不覆盖日；MiniMax 英/中文 Blog 与 Agent Tech 可访问但正文日期不到目标。对两源有组织 GitHub `created:2024-12-02..2024-12-04` 查询（均 0、非截断）及官方域名定日/主题检索，现阶段不能从这些入口证明完备，按正文 §5 保留需要的官方原件。
- 只扫描到期日组，没有用 vLLM 等每周版本列表、其他机构全年论文/年度检索结果当作日报来源队列；无实际需要启动的按需版本或会议扫描。各篇精确版本、证据上下限和 Books 决定在[报告正文](../../04/README.md)。
