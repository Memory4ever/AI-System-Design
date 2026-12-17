# Daily 2023-09-05 原始来源与筛选停点

唯一处理日：2023-09-05 日报；来源窗为 2023-09-04 北京时间。2026-12-12 11:14 +08:00 起实查。只拥有本日 README 与本目录；不写 Books、索引或学习状态。

续查、逐条 Cross 标记、OAI 限界及后批确版筛选见 [ARXIV_RECOVERY.md](ARXIV_RECOVERY.md)。

## arXiv 同期公告

- 名义日程来自 [arXiv 公告及发号历史规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)及[官方日程说明](https://info.arxiv.org/help/availability.html)。美东 09-03 周日 20:00 EDT → 北京 09-04 08:00；美东 09-04 周一 20:00 EDT 名义上是北京 09-05 08:00，Labor Day 的延期作用于后者，不表示前者无批次。日期用于划界，不声称实际分钟。
- Wayback CDX 的 `url=arxiv.org/list/cs/new` 与 `.../cs.DC/new`、`from=20230904000000&to=20230905235959`、HTTP 200 条件均回空。对 12 分类的 `new/recent` 做同窗尝试，其他部分查询 TLS 未完成，不能据此宣称无快照。另查 `cs/recent` 的 09-04～06，返回 [20230906223234 原站快照](https://web.archive.org/web/20230906223234id_/https://arxiv.org/list/cs/recent)。Wayback availability 的 `timestamp=20230905080000` 请求同样返回这一更晚快照，不是 09-05 当日快照。
- 该快照原站导航列 `Wed, 6 Sep 2023` 的 `skip=0`、`Mon, 4 Sep 2023` 的 `skip=861`、`Fri, 1 Sep 2023` 的 `skip=1110`，中间没有 09-05。按页偏移差为 249 条目录项，非 249 个相关或去重家族；快照显示 09-06 首 25 条而没有展开 09-04。CDX 查导航原 URL `arxiv.org/list/cs/pastweek?skip=861&show=25`（09-06～07）回空。恢复时要查这批对应正文与后续页，或 09-05 早段仍保有 09-04 条目的原站 `recent`。不把目录标签或实时网页的日期查询参数当作逐篇的实际公开时间。
- 向 Wayback availability 请求 12 分类的 `new/recent`，`timestamp=20230905080000`；没有一种返回 09-04/05 当天快照，最近返回的较晚或较早，部分 `new` 无回执。解包下面的官方 `recent` HTML，实际区分页内 H3、导航及目标 H3 下的条目。另取 [cs/new 20230906231553](https://web.archive.org/web/20230906231553id_/https://arxiv.org/list/cs/new)，全部三个分栏均为 09-06，不当作本窗原榜。

| 官方原站快照 | 09-04 目标分组或恢复位置 | 当窗覆盖边界 |
| --- | --- | --- |
| [cs.AR recent](https://web.archive.org/web/20230908130346id_/https://arxiv.org/list/cs.AR/recent) | 实显两项：`00304`、`00181` | H3 已读至下一组 09-01；未见 New/Cross/Replacement 标签 |
| [cs.PL recent](https://web.archive.org/web/20230908131224id_/https://arxiv.org/list/cs.PL/recent) | 实显三项：`00192`、`00608`、`00595` | 无整体分栏，但复读 HTML 证实后两行标 Cross，来源分别为 cs.SE、cs.DC；`00595` 与 cs.PF 同一家族 |
| [cs.PF recent](https://web.archive.org/web/20230908131151id_/https://arxiv.org/list/cs.PF/recent) | 实显四项：`00595`、`00407`、`00166`、`00060` | 同上；`00166` 为通用容器构建，定点验是否涉及模型部署特殊边界 |
| [cs.MA recent](https://web.archive.org/web/20230908130748id_/https://arxiv.org/list/cs.MA/recent) | 实显四项：`00520`、`00327`、`00307`、`00160` | 同上；去除重复后四个实际日期分组合计 12 个 ID，未把通用博弈／学习条目自动作为 Agent 候选 |
| [cs.OS recent](https://web.archive.org/web/20230908131042id_/https://arxiv.org/list/cs.OS/recent) | 09-08、09-06 后直接跳到 08-22；无 09-04 导航或 H3 | 仅表示该时期此分类的 `recent` 未列当日事件 |
| [cs.CL recent](https://web.archive.org/web/20230908125349id_/https://arxiv.org/list/cs.CL/recent)、[cs.LG recent](https://web.archive.org/web/20230908130637id_/https://arxiv.org/list/cs.LG/recent)、[cs.AI recent](https://web.archive.org/web/20230908125314id_/https://arxiv.org/list/cs.AI/recent) | 有导航 `skip=147/505/311`，较早一组偏移 `176/577/354`；没有目标 H3 | 所见正文是 09-08 首 25；导航非逐项证据 |
| [cs.CV recent](https://web.archive.org/web/20230906223319id_/https://arxiv.org/list/cs.CV/recent)、[cs.RO recent](https://web.archive.org/web/20230908131258id_/https://arxiv.org/list/cs.RO/recent)、[cs.IR recent](https://web.archive.org/web/20230908130455id_/https://arxiv.org/list/cs.IR/recent) | 有导航 `skip=237/105/37`，较早一组偏移 `313/120/41`；没有目标 H3 | 只显示较近日期前 25 条 |
| [cs.DC recent](https://web.archive.org/web/20230902143633id_/https://arxiv.org/list/cs.DC/recent) | 09-02 抓取早于待查批次 | 缺后续覆盖 09-04 的抓取，不能据此记无命中 |

表中短号均以 `2309.` 开头。导航偏移只界定公告索引中的范围，不证明这些目录条目都是新论文。

又以目标偏移核 `cs/CL/LG/AI/CV/RO/IR` 的 `pastweek?skip=<偏移>&show=25` 和 `recent` 别名（Wayback availability，`20230907100000`），均无同期快照；仅 IR 的 `pastweek` 查到 2022-12-21 的不相关快照。这不排除尚未恢复的其他页大小、镜像或邮件存档。

## 单篇公开日

只从 09-04 报告交接抽取三个待验 ID；本日重新请求 v1 和三个 DataCite 原响应。arXiv v1 投稿三项都在周四 14:00 EDT 至周五 14:00 EDT 内，适用同一周日 20:00 EDT 最早界；官方规则为见到分配后的最终 arXiv ID 时已经发生 announcement。用 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)，不拿 `created` 或 arXiv HTML 的 `citation_online_date` 代替 `registered`。三项 DOI 为精确家族根、publisher arXiv；API client 均为 `arxiv.content`、state 均为 `findable`，与 v1 家族身份一致。组合区间首尾同在北京 09-04，且下界不晚于上界。只限定 arXiv 公告日，不证明全球首发、公告时刻或 Cross/修订覆盖。

| v1 原件 | v1 投稿 UTC | DataCite 原件与 registered UTC | 北京时间可能区间 |
| --- | --- | --- | --- |
| [YaRN](https://arxiv.org/abs/2309.00071v1) | 2023-08-31 18:18:07 | [10.48550/arxiv.2309.00071](https://api.datacite.org/dois/10.48550/arXiv.2309.00071)，`2023-09-04T01:06:24.000Z` | 09-04 08:00 至 09:06:24 |
| [RLAIF](https://arxiv.org/abs/2309.00267v1) | 2023-09-01 05:53:33 | [10.48550/arxiv.2309.00267](https://api.datacite.org/dois/10.48550/arXiv.2309.00267)，`2023-09-04T01:10:54.000Z` | 09-04 08:00 至 09:10:54 |
| [LCBM](https://arxiv.org/abs/2309.00359v1) | 2023-09-01 09:34:49 | [10.48550/arxiv.2309.00359](https://api.datacite.org/dois/10.48550/arXiv.2309.00359)，`2023-09-04T01:13:02.000Z` | 09-04 08:00 至 09:13:02 |

LCBM 精确 v1 的摘要是两个语料，不借 v4 的三个语料或其定稿效果。v1 PDF 页眉与正式 ICLR 日期冲突；题注不能证明 2023 ICLR 发布，不把后来定稿当作 v1。

## 月榜主题补检

停止范围：arXiv `/list/<分类>/2023-09?skip=0&show=100`，只取第一批 ID 至 `2309.00650` 作为查漏缓冲。选这一边界的元数据线索：[00600 登记](https://api.datacite.org/dois/10.48550/arXiv.2309.00600)在 09-04 UTC，[00650](https://api.datacite.org/dois/10.48550/arXiv.2309.00650)和 [00700](https://api.datacite.org/dois/10.48550/arXiv.2309.00700)在 09-06 UTC。近边界样本：[00616](https://api.datacite.org/dois/10.48550/arXiv.2309.00616)登记 09-04 01:18:58Z、[00617](https://api.datacite.org/dois/10.48550/arXiv.2309.00617)登记 09-04 01:19:00Z、[00618](https://api.datacite.org/dois/10.48550/arXiv.2309.00618)登记 09-06 03:01:00Z。这是抽样定界，不是 ID 顺序的公告证明、也不排除同时期其他月号的修订或交叉；00617 的周日提交本身提示不能把常规 cutoff 直接套给所有早号。

| 入口 | 事实停止点（抓取首末 ID） | 主题 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/2023-09?skip=0&show=100)、[cs.LG](https://arxiv.org/list/cs.LG/2023-09?skip=0&show=100)、[cs.AI](https://arxiv.org/list/cs.AI/2023-09?skip=0&show=100) | 100 各；00071–03118、00023–01610、00029–09125 | LM、注意力/长上下文、偏好、适配、评价、模型驱动规划 |
| [cs.CV](https://arxiv.org/list/cs.CV/2023-09?skip=0&show=100)、[cs.RO](https://arxiv.org/list/cs.RO/2023-09?skip=0&show=100) | 100 各；00005–01036、00176–04185 | 扩散生成、跨模态接地、世界模型、VLA |
| [cs.DC](https://arxiv.org/list/cs.DC/2023-09?skip=0&show=100)、[cs.AR](https://arxiv.org/list/cs.AR/2023-09?skip=0&show=100)、[cs.PL](https://arxiv.org/list/cs.PL/2023-09?skip=0&show=100) | 100、84、80；00269–14996、00181–17224、00192–17446 | GPU 共享、分布式训练/推理、内核、编译 |
| [cs.OS](https://arxiv.org/list/cs.OS/2023-09?skip=0&show=100)、[cs.PF](https://arxiv.org/list/cs.PF/2023-09?skip=0&show=100)、[cs.IR](https://arxiv.org/list/cs.IR/2023-09?skip=0&show=100)、[cs.MA](https://arxiv.org/list/cs.MA/2023-09?skip=0&show=100) | 14、48、100、68；00898–14821、04259–17224（榜首还含 00060 和 00407 的跨类项）、00347–13259、00920–17433（含 00327 跨类项） | 资源调度、服务性能、检索增强、Agent 协作 |

标题切入词包括 `language model / LLM / foundation model / Transformer / alignment / low rank / MoE / retrieval augment / diffusion / world model / agent / scheduling / GPU / compiler / inference`。页尾 ID 是实际抓取的最后一条，不是按号排序或停止于该号的保证；已扫描抓到的整页标题来保留早号 Cross 线索。标题命中不自动入池；还需非关键词相关标题补读及同期公告补证。

| 精确身份 | 首轮处置与理由（尚非复核结论） |
| --- | --- |
| [2309.00215v1](https://arxiv.org/abs/2309.00215v1) | 完整题摘；通用 proposal 高分与下游多模态表现可脱钩，按文本语义选 relevant annotations 后评价。值得核对人工对照与一致性，潜在 Ch66。 |
| [2309.00363v1](https://arxiv.org/abs/2309.00363v1) | 完整题摘；对数据不出域条件下的联邦 PEFT 先定点查是否确有通信/驻留/质量的对照证据，而非因提供接口与 benchmark 即入选。 |
| [2309.00398v1](https://arxiv.org/abs/2309.00398v1) | 完整题摘；静态首帧提供视觉锚，文本与首帧共同条件化视频 latent diffusion，训练真首帧与推理生成首帧存在分布差。核对作者早发与对照，潜在 Ch24。 |
| [2309.00558v1](https://arxiv.org/abs/2309.00558v1) | 完整题摘；用配额与 profiler 共同调度空间和时间 GPU 份额；先核适用于哪些 workload、是否真的包含可转移的资源隔离边界及 SLO 反例，潜在 Ch63。 |
| [2309.00230v1](https://arxiv.org/abs/2309.00230v1) | 完整题摘；固定对话动作集合换成 token 级 action policy，可生成未枚举动作。并非见传统任务就排除，待看受测边界是否支持独立的开放动作空间判断。 |
| [2309.00254v1](https://arxiv.org/abs/2309.00254v1) | 完整题摘、重要安全线索待单独复核；可核的是在 GPT-2 小模型的特定证据和安全边界，不推演攻击构造。 |
| [2309.00087v1](https://arxiv.org/abs/2309.00087v1)、[2309.00208v1](https://arxiv.org/abs/2309.00208v1) | 完整题摘；前者是面向临床人员的综述与教程，后者是既有模型在韩国披露文本的应用评估，未给新的可转移模型/系统机制。 |
| [2309.00240v1](https://arxiv.org/abs/2309.00240v1)、[2309.00327v1](https://arxiv.org/abs/2309.00327v1)、[2309.00407v1](https://arxiv.org/abs/2309.00407v1) | 完整题摘；前者将既有检索与指令微调应用于事实判别，没有新的检索／可信证据接口；后两项为传统 BDI/ROS2规划与通用 edge OpenCL offload，不是模型驱动动作或 AI 计算证据。 |
| [2309.00237v1](https://arxiv.org/abs/2309.00237v1) | 完整题摘；明确比较合成临床笔记与真实笔记训练，不能仅用医疗主题排除。待定点判定证据是否改变 Ch27 的受限合成数据替代判断。 |
| [2309.00608v1](https://arxiv.org/abs/2309.00608v1) | 完整题摘；把编程补全引擎变成解码时的可行 token 约束，并在相同生成预算下比有效／正确代码补丁。可检查 Ch20 约束解码与语义正确性边界；不涉及利用开发。 |
| [2309.00613v1](https://arxiv.org/abs/2309.00613v1) | 完整题摘；迭代 latent 状态让已接受改动可进入后续编辑，可独立验证局部和全局的变更保留与漂移，潜在 Ch24。 |
| [2309.00614v1](https://arxiv.org/abs/2309.00614v1) | 完整题摘；在不同对手模型下比较检测、输入处理和对抗训练，安全和鲁棒性结论需专项复核；不采录攻击过程。 |
| [2309.00615v1](https://arxiv.org/abs/2309.00615v1)、[2309.00616v1](https://arxiv.org/abs/2309.00616v1) | 完整题摘；前者通过 ImageBind 共享表示将 3D 对齐引入已有 LLM 而不需 3D 指令数据，后者用合成多尺度 2D 视图及 3D mask 对应，绕开需要同步拍摄真 2D 图像的依赖。潜在 Ch23；需定点检查早稿、监督预算、遮挡退化和评价验证，不按架构标签直接收录。 |

同论文按 ID 去重。上述不是全月榜逐项审评，也不是穷尽当日召回。还需查更早作者正文及确版修订：现查 `00215 / 00230 / 00237 / 00254 / 00363 / 00398 / 00558 / 00608 / 00613–00616` 的 v1 投稿在周四至周五同一常规段，精确 DOI 客户均为 `arxiv.content`、状态 `findable`、登记在 09-04 UTC 01:09:42～01:18:58，给出 arXiv 公告日书面线索，不自动判定全球首公开或入池。

## 非作者首批准入校准

2026-12-12 11:16 +08:00 起将 YaRN、RLAIF、可能漏收的 LCBM 及样本排除发送给非作者同行，等待时继续日源、确版日期和后批主题补检。非作者 `01a2682b-a3b9-79a1-9986-8a520287bf7c` 回读五份完整 v1 摘要并在其独立答复中准入三项：保留 YaRN／RLAIF 的原边界，LCBM 窄准入按真实行为字段作为监督的训练数据取舍，要求证据审阅核定字段消融和迁移切分。维持 FactLLaMA（既有检索＋指令微调的应用）与 BDI/ROS2（传统时序规划和执行交替）排除。校准不覆盖其余主题、证据结论和 Books。协调者负责后续整日报复核。

## 12-16 日源定点续查

本轮沿用北京时间 2023-09-04，不读其他日报。以下记录本窗实际续查，未检查的旧状态不要顺延成零命中。

- **Qwen：** [官方原仓当日提交 API](https://api.github.com/repos/QwenLM/Qwen-VL/commits?since=2023-09-03T16:00:00Z&until=2023-09-04T15:59:59Z&per_page=100)默认分支一页 9 条，随后按合并单核公开日期与文件。时间均为 GitHub `merged_at` 原 UTC，换算仍在本窗；这不是拿作者本地 commit 时间推断公开。

| 合并单 | `merged_at` | 本窗技术判断 |
| --- | --- | --- |
| [#53](https://api.github.com/repos/QwenLM/Qwen-VL/pulls/53) `8122c12` | `2023-09-04T07:23:00Z` | 四个文件，含 [确版评测脚本](https://raw.githubusercontent.com/QwenLM/Qwen-VL/8122c125d48374d0f2c966fa8d05d0a803a574fa/eval_mm/seed_bench/eval.py)：对已有选择题候选比较目标词元平均损失，再与答案比较。是开源复现入口，未提供新的评价构念、可比性纠错或模型变更。 |
| [#54](https://api.github.com/repos/QwenLM/Qwen-VL/pulls/54) `4ac1839` | `2023-09-04T07:40:59Z` | 三个文件改动，[确版文档](https://raw.githubusercontent.com/QwenLM/Qwen-VL/4ac1839e1eaf351bbcf17c25526dafa6d6327adf/eval_mm/EVALUATION.md)列 ChartQA／GQA／OCRVQA／AI2Diagram 数据入口和执行选项；是已有任务的适配与复现，不见新的证据条件或评分纠偏。 |
| [#55](https://api.github.com/repos/QwenLM/Qwen-VL/pulls/55) `ef1f8d1` | `2023-09-04T08:27:23Z` | 三个 README 更新；与 #53 是同一批评测的公告，不按新模型或新候选重复。余六条提交标题为 README、News、logo、合并或已计入 #54 的子提交。 |

  [Qwen-VL 首版技术稿](https://arxiv.org/pdf/2308.12966v1)已经公开这两个模型，[模型卡提交史](https://huggingface.co/Qwen/Qwen-VL-Chat/commits/main)可见 08-22 早期条目，当前页所见的目标窗两侧为 08-29 和较晚条目；[arXiv 版本史](https://arxiv.org/abs/2308.12966)第二版投稿为 09-14，不据当前主分支把后补评测倒灌为当日新模型。独立复核可抽查 #53 的代码实际新增，以及与 #55 的关系。
- **Anthropic / OpenAI：** 查询官网域、以 09-04 为中心的研究／模型标题；[Anthropic 官方 News 历史索引](https://www.anthropic.com/news?subjects=alignment)检索回显的近窗相邻条目为 08-23 Claude 2 on Bedrock 和 09-07 Claude Pro，09-19 RSP 不入窗；当前直接打开页面能读到的是现期页面，未可靠恢复 Research 目录历史分页。OpenAI [Newsroom Research](https://openai.com/news/research/) 当前卡片和 [Research Index](https://openai.com/research/index/) 的首屏未到目标日；分别保留原 Research 待切片，不能以官网现期页或搜索无命中报零。
- **Baidu：** [官方产品历程](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)核了 08-31 全量开放、09-13 插件平台和 10-17 ERNIE 4.0，不属于 09-04。它不代替 ERNIE 技术文章目录。百度署名 VideoGen 的确版已在本报告 arXiv 下审阅，不重复计，也不能倒推其为 ERNIE 发布。
- **其余日源：** 已有具体停止点见 [正文 §2](../../05/README.md#2-来源覆盖)。本轮未恢复 Google DeepMind／Research 论文年档目标日、Meta 历史研究列表、DeepSeek／Kimi 早期可限定目录、Z.ai 研究日期切片、Seed 论文历史分页或 MiniMax 同期原文；这些仍按正文的待办记录。没有访问暂停源，不从期后产品路线反推本窗零命中。MiMo 沿用原有来源对象尚不存在的判断。

## 定点补齐日源切片

2026-12-16 复取相应发行档和原文，只对北京时间 2023-09-04 做日源判断；不将窗口两侧条目计入候选。

- **OpenAI：** [官方 RSS](https://openai.com/news/rss.xml) 取全部 1,470 个有 `pubDate` 的条目，解析 RFC 2822 后换算 +08:00。以 08-29～09-09 为两端校验区间，只有 08-31 15:00 教学指南和 09-06 15:00 DevDay；目标日零条目。关闭这个官方发行档切片，不推断所有研究者渠道或已移除文章也无命中。
- **Anthropic：** 直接复取 [09-04 Research](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research) 和 [09-06 Index](https://web.archive.org/web/20230906010347id_/https://www.anthropic.com/index)，所见研究最新 08-08、新闻最新 08-23；[2024-01-17 News](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news) 的 08–09 月正文日期字段从 `2023-08-23T07:00:00-07:00` 直接至 `2023-09-07T06:00:00-07:00`，后续还有九月日期，非空页。同期研究和新闻两路档案均无目标日条目，按实际取得的档案范围关闭，不外推私有或未归档发行。
- **Google：** 目标日官网定点结果新增 [DeepMind 09-04 论文原页](https://deepmind.google/research/publications/16942/)；方法与对照是固定热压系综自由能及水相实验，属 ROADMAP 暂缓的科学领域应用，未提出可直接迁移的基础模型机制，不入候选。09 月 Google Research 博客在 09-06 起；完整日级 Publications 仍缺，RLAIF 的具名证据不改变该缺口。
- **Meta：** 具名安全报告 [Building Generative AI Features Responsibly](https://about.fb.com/news/2023/09/building-generative-ai-features-responsibly/) 的发布页为 09-27，并附相应资源，PDF 页脚的 `SEPTEMBER 2023 | 04` 中 `04` 是页码，不是 09-04。只按发布事实排除该线索，不审攻击内容。RA-CM3 继续沿用更早正式全文的去重结论，历史研究日切片仍未恢复。
## 09-04 具名来源与写前交接

- Seed 年筛实读 11/11，08-28 MagicEdit 与 09-09 AudioLDM 2 夹窗；研究／模型博客升序最早分别 2025-02-12、2025-01-20，不能替代同期发布。对 ByteDance `I4405256866` 和 Baidu `I98301712` 分别限制 OpenAlex `from_publication_date=to_publication_date=2023-09-04`，首屏 count 都为 0；仅辅助发现，不证明来源无发布。
- [PaddleNLP develop 日切片](https://github.com/PaddlePaddle/PaddleNLP/commits/develop/?since=2023-09-04&until=2023-09-05)实际 17 条、无下一页，`committedDate` 转 +08:00 后过滤出当窗八条。[22:19:15](https://github.com/PaddlePaddle/PaddleNLP/commit/77443ffc1ccaace7a009d2c55319871f92a6c890)自动选择最新 checkpoint 并允许显式覆盖，不是新格式或可靠恢复证明；[12:28:05](https://github.com/PaddlePaddle/PaddleNLP/commit/c765bb2ef7cdd8691c3a84872e53b66a3aca798a)将生成设置与模型配置分开并补 logits/streamer 验证，不是新的采样机制；[11:35:18](https://github.com/PaddlePaddle/PaddleNLP/commit/19a6e5da103e9b38abb5906fca2567d309388237)为 ChatPaper 示例更换 ERNIE SDK，不是 API 模型发布。其余五条是训练接入、flag、CI、import、collate 修正。只给分支与提交事实，正式版本仍待同期原件。
- [Repilot v1 Table 3](https://arxiv.org/pdf/2309.00608v1#page=10)，`MODEL-SAMPLING` [Ch20「Logit penalties 与约束的边界」](../../../../../books/part-02-model/20-sampling.md#logit-penalties-与约束的边界)保留静态 grammar mask；建议在硬约束解释后加一个非攻击的程序生成例：同一语法中，当前代码可见的名称和类型改变可接续候选；补全器可作为上下文相关的合法性查询，不代替完整编译、测试或人工核对。仅保留受测单块修复中可编译率和正确修复数分母不同的反例，计入查询与后验成本；不给自动修复安全承诺，不提取利用或攻击技术。
- [OpenIns3D v1 §§3–5、Tables 4–6](https://arxiv.org/html/2309.00616v1#S5)，`MULTIMODAL-REPRESENTATION` [Ch23「融合」内专用点云／早融合段](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#early-fusion)：建议在点云直读的相邻段旁加另一接口。3D 提案保留实例身份，渲染出的多张 2D 视图只为提供开放词表语义，再把读数对回同一 3D 实例；不能把合成视图当额外传感器，也不由标签开放性推出免 3D 几何监督。视角不足、遮挡、提案漏掉或回写错位都可能丢失观察支持；更多视图和复查须计费，跨域对照下降。Ch23 已有网格／点序列及渲染回投通论，此处只补候选身份与语义消费者的分工。
- 上两段是写前协调材料，不是独立 PRE 通过或书稿。最小核为两章锚点与上述原件的分责、反侧。Ch13 已有独立 POST 复用，不触碰。

## 12-16 具名机构边界续核

仅核北京时间 2023-09-04 的既有线索。目录当前可见范围、原仓对象或 Git 提交日期、正式公开发布不是同一口径；下列各项不为期后材料另开日报。

| 日源 | 实查与处置 | 停止范围及外部缺件 |
| --- | --- | --- |
| Google DeepMind / Google Research | [DeepMind Publications p9](https://deepmind.google/research/publications/page/9/) 实读按日排序切片，09-10 与 08-31 之间只有 09-04 的 [Gibbs 自由能原页](https://deepmind.google/research/publications/16942/)，沿用科学领域应用排除。[Google Research 09 月博客](https://research.google/blog/2023/09/)最早为 09-06 TSMixer；[Publications 年度/主题请求](https://research.google/pubs/?year=2023&area=machine-intelligence)返回的原 HTML 仍是全站 1–15/11914，2023 框未选中，不是 2023 或日级结果。以 09-04、LLM/模型及现有 RLAIF 具名查询，没有取得另一条当窗 Google Research 官方技术原件，不重复计 arXiv。 | DeepMind 现有选刊切片、Google Research 博客切片可收；Google Research 论文侧只缺能定日的官方历史列表或同窗具名原发布，不把年度筛选或索引无命中当整站零。 |
| Meta / FAIR | [官方 Publications p24 原 HTML](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24) 实读 2023 年相邻卡，09-06 是 Deep Exploration for Recommendation Systems、09-03 是 RA-CM3，随后是 08-30；p25 已至 08-22。夹窗无 09-04 卡。RA-CM3 的同贡献更早公开及 09-27 安全报告窗外判断不变。 | 现有官方目录夹窗和具名去重可收；若取得同期历史目录，或当前目录之外具名的同窗第一方技术发布，才重开其对应范围。 |
| DeepSeek | 对照 [Coder](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)／[LLM](https://api.github.com/repos/deepseek-ai/DeepSeek-LLM) 原仓的 `created_at`（2023-10-20、11-29 UTC），[Coder 6.7B base](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base)／[LLM 7B base](https://huggingface.co/api/models/deepseek-ai/deepseek-llm-7b-base) 官方模型对象 `createdAt`（10-23 16:15:39Z、11-29 03:08:22Z），以及 [Coder](https://arxiv.org/abs/2401.14196v1)／[LLM](https://arxiv.org/abs/2401.02954v1) 的 2024-01 作者原稿。该组可核对象均在窗后；不把对象创建日写成模型公开日。 | 关闭这两个具名家族的日期回查。透明度页不是 2023 全历史；仅缺 09-04 同期原发布或明确指出更早同核心正文的机构材料，不再反查现行目录起点。 |
| Moonshot / Kimi | [官方平台 Blog](https://platform.kimi.com/blog)所见最早到 2024-05-29。[官方组织可见原仓按创建升序前五](https://api.github.com/orgs/MoonshotAI/repos?type=public&sort=created&direction=asc&per_page=5)：2023-03-28 的 `.github` 与 `moonshotai.github.io` 在前，下一项 [Cookbook](https://api.github.com/repos/MoonshotAI/MoonshotAI-Cookbook) 创建于 2023-11-10。实查 `.github` 默认分支截至窗末五条均为 03-28 README/初始化；站点默认分支截至 10-11 返回空数组。都未给当窗模型、技术报告或发布凭证。 | 原仓和平台 Blog 的指定切片已处理；空历史不证明当年没有其他渠道或旧分支。只等 09-04 的旧官网/作者发布或带正文的同期回放；媒体所称 10 月产品上线不充作同期稿。 |
| Z.ai / 智谱 | [ChatGLM2-6B 原仓时间片](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?since=2023-09-01T16%3A00%3A00Z&until=2023-09-07T15%3A59%3A59Z&per_page=100)仅一条。[确版 0d71638](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits/0d7163868f88ee230b0f551c1475bf8e1ba6d168) 的 author/committer 均为 09-04 15:47:55Z，合北京时间 23:47:55，只改 `README.md`：把父版已存在的更大 ChatGLM 体验链接移至页首，没有代码、权重或新接口。32K [作者更新表](https://github.com/zai-org/ChatGLM2-6B#更新信息)为 07-31，[ChatGLM3 仓库](https://api.github.com/repos/zai-org/ChatGLM3)10-26 UTC 才创建。 | 关闭原仓当窗文档信号和 32K/GLM3 具名线索；官网 Research 没有可复核的 09-04 历史切片，只有取到同期研究条目或能绑定该日的第一方发布才重开，不报机构零命中。 |
| MiniMax | [公司港交所招股书里程碑](https://www.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)写 abab5.5 为 2023-05、星野为 2023-09、Speech-01 为 2023-11。星野只到月，且是应用产品上线，未见同窗模型机制/评价的变更，不为该产品线索追日或计候选。现行 [Research/Blog](https://www.minimax.io/blog)和[备案说明](https://code.minimax.io/doc/zh/terms-of-service.html)不能给出 09-04 技术公开日。 | abab5.5、星野、Speech-01 具名线索已处置。必要缺件仅为能绑定 09-04 的早期模型报告、版本公告或同期技术档；不由招股书月份或备案号补造日。 |

Seed 和百度沿用上节已实查切片及同期原件缺口；不重扫 Qwen、OpenAI、Anthropic，不访问暂停的混元。此段不是独立整日复核。
