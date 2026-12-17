# 2023-11-28 Daily 发现与首批校准

作者仅写当日与当日来源；不写 Books 或共享索引。执行日 2026-12-11，BJT 来源窗 2023-11-27（UTC [11-26 16:00, 11-27 16:00)），启动无日报及同日停点。

## 原榜和实际主题入口

[CS 11-27 05:25:13Z 回放](https://web.archive.org/web/20231127052513id_/https://arxiv.org/list/cs/new) HTTP 200，1,578,140 bytes，SHA-256 `2dda4771c3a285ec4add0e0101e5306a608cd4f6b4547c2ebd22a802d4c34d46`。明示 Wed Nov 22–Fri Nov 24 来稿、announced Mon Nov 27；[同期官方时钟](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)给出常规 11-26 20:00 EST 为 11-27 09:00 BJT，感恩节延期按实际榜确认批次，不由名义日程倒推个别条目。实取 New #1–418、Cross #419–519、Replace #520–803（末条 2311.13559、HTML 尾闭合）。这不是把 803 条都放进审阅队列。

提取标题、学科、完整题摘入口至 #803，用 CL/LG（LLM、Transformer、预训练、对齐、推理与压缩）、AI/MA/IR（agent、检索及工作流）、CV/RO（跨模态、扩散生成、world model/VLA）、DC/AR/OS/PL/PF（算子、GPU 训练/服务、量化、稀疏、并行）联合词表；补检摘要中的 speculative decoding、mixture of experts、vision-language model、RAG、GPU kernel、pipeline parallel、KV cache。以实际语义和版本去重，不以宽命中或单一关键词判定入选。日期域名补检用 `after:2023-11-26 before:2023-11-28` 联合官方域名、LLM/AI research 主题，明显返回其它年份或目录，不代日级原件。

## 首批题摘与拟准入（历史）

精确 v1 的完整题摘见旧榜 New 段和以下原件。下表是首轮发现的历史快照；最终状态看本页终核入口。

| 榜位与原件 | 暂拟长期判断 |
| --- | --- |
| #7 [HalluciDoctor](https://arxiv.org/abs/2311.13614v1) | 合成视觉指令不能当可信监督；交叉核对数据清洗与反事实补齐应区分，检查数据噪声与长尾共现各自的作用。 |
| #17 [Prompt Risk Control](https://arxiv.org/abs/2311.13628v1) | 现为归属保留；匿名原件已见同内容，缺确版公开时钟。 见[日报 §5](../../28/README.md#日期或资格保留)。 |
| #56 [Sample-Efficient Training for Diffusion](https://arxiv.org/abs/2311.13745v1) | 现为归属保留；匿名版已见相关定理及推论，缺确版公开时钟。 见[日报 §5](../../28/README.md#日期或资格保留)。 |
| #171 [PrivateLoRA](https://arxiv.org/abs/2311.14030v1) | 分拆模型引入通信，改传低秩残差而非原维度激活改变部署可行区间；不能由此认证隐私或推广到任意网络。 |
| #262 [CRISP](https://arxiv.org/abs/2311.14272v1) | N:M 与块稀疏组合把类别裁剪与执行格式耦合，作为视觉分类和固定子集的局部设计证据，不写成通用 LLM 剪枝。 |
| #343 [Language Model Arithmetic](https://arxiv.org/abs/2311.14479v1) | 现为归属保留；仓库窗前公开，不等于论文确版正文公开。 见[日报 §5](../../28/README.md#日期或资格保留)。 |
| #372 [Natural-language Feedback](https://arxiv.org/abs/2311.14543v1) | 排名只给偏好方向，具体批评和修订给可执行监督；需分开反馈数据量、迭代预算与评价者。 |
| #409 [Calibrated Language Models Must Hallucinate](https://arxiv.org/abs/2311.14648v1) | 将单次出现、不可核任意事实的统计限制和系统事实区分，不能普遍解释幻觉。已核 [微软研究页](https://www.microsoft.com/en-us/research/publication/calibrated-language-models-must-hallucinate/) JSON-LD `datePublished=2023-11-28T21:08:33+00:00`（BJT 11-29），晚于本榜，不重计。只界定该已知页面，不外推作者全部渠道。 |

代表排除：#28 只作医疗应用范围排除；#306 机器人 foundation model 综述完整题摘只给任务分类和未来方向，未给新的实证边界；#106 完整题摘只用药物问答来支持多阶段 rationale 框架，暂不以该领域指标作一般 RAG 证据。#15、#19、#54 及 Replacement 反向获取、规避等主题只做非操作性排除或防御范围判断，不持久化做法；待独立核覆盖边界。

## 当前有效原件与可恢复待办

本节是启动时的历史游标，不作当前完成判断。当前请从[终核入口](#终核入口与代表排除)和[独立全表回执](CALIBRATION.md#交接状态)接手。

高信号修订：已从本日 Replacement 榜和官方版本史确定以下父子：#604 [VISIT v1→v2](https://arxiv.org/abs/2305.13417v2)、#605 [Clembench v2→v3](https://arxiv.org/abs/2305.13455v3)、#609 [CrossGET v2→v3](https://arxiv.org/abs/2305.17455v3)、#631 [Think-on-Graph v4→v5](https://arxiv.org/abs/2307.07697v5)、#640 [MovieChat v1→v2](https://arxiv.org/abs/2307.16449v2)、#647 [Graph of Thoughts v2→v3](https://arxiv.org/abs/2308.09687v3)、#715 [污染测量 v1→v2](https://arxiv.org/abs/2310.17623v2)、#768 [FIKIT v1→v2](https://arxiv.org/abs/2311.10359v2)、#769 [户外测试 v1→v2](https://arxiv.org/abs/2311.10538v2)只允许防御范围、#771 [Rethinking Attention v1→v2](https://arxiv.org/abs/2311.10642v2)、#772 [ProAgent v1→v2](https://arxiv.org/html/2311.10751v2)、#777 [MUVO v1→v2](https://arxiv.org/abs/2311.11762v2)、#796 [White-Box Transformers v1→v2](https://arxiv.org/abs/2311.13110v2)、#800 [diffusion feedback v1→v2](https://arxiv.org/abs/2311.13231v2)。#772 精确正文已由我在 11-22 的 [校准](../daily-20231122/CALIBRATION.md#拟入与待定项)查过，当前只见单位/作者字段变化及版面修饰，不另评分。其它需对关键表格或方法做父子定点差分，不能用版本号认定实质。

其余题摘停点：#12、#20、#24、#57、#83、#85、#110、#139、#169、#170、#174、#184、#199、#205、#213、#270、#294、#360、#371、#374、#382、#400、#418 已取得同期完整题摘要进入贡献判定；除本页明确排除外，不称已关闭。Cross 只对实际主线主题命中核首先公开及交叉登记关系。

## 定点版本比较与机构续查

- #609 [CrossGET v2](https://arxiv.org/html/2305.17455v2) → [v3](https://arxiv.org/html/2305.17455v3#S4.T6)：拟按重要评价修订校准。表 6 的 COCO Caption / BLIP2-OPT6.7B 微调结果，在原 beam 列仍是 16.2 → 21.6；新增 greedy 列的独立同模式对照是 46.2 → 75.7，ToMe 微调在两列分别为 21.5、75.1。不能用新增 75.7 除旧 16.2 归因给 token 合并；CIDEr 144.5 → 143.1、BLEU@4 42.5 → 42.0 不应读成 greedy 独立重新测得。C.13 表 26 的 OPT2.7B 同样分列（22.3 → 30.5、52.4 → 84.1，ToMe greedy 为 86.7）；C.14 表 27 比较裁剪 ViT+Q-Former 与 ViT+LLM 时，CIDEr 在 2.7B 和 6.7B 的差分别为 −0.7 和 +0.4，不能只选大者外推。v3 另增 Hourglass、DynamicViT、EViT 等对照，不把模式对照读成新机制。所核表注未交代推理 GPU、吞吐单位、请求并发/SLO 或重复预算（Not Disclosed 于这些表项）。
- #715 [污染测量 v1](https://arxiv.org/html/2310.17623v1) → [v2](https://arxiv.org/html/2310.17623v2)：拟接受窄评价纠错、仅报告。摘要五改四，与两版 §4.3 都只列举四个通用公开模型一致；两版表 2/附录 D 都还有第五栏，不能写成删去第五栏实验。表 2 将 `AI2-ARC` 改为 `Arc-Easy`（n=2,376，未见该行 p 值更新）；§4.3 将唯一具名较低 p 值限定为多重检验后处于解释边界。不能推广到全 ARC、不可访问模型或证明不存在污染。只保留评价范围，不记录可操作的规避做法。
- #768 [FIKIT v1](https://arxiv.org/html/2311.10359v1) → [v2](https://arxiv.org/html/2311.10359v2)：关键任务表新增 Dataset 列和 Google Street View 数据来源；v2 扩充高/低优先级空隙的调度说明，但 v1 已有该机制、示例排程与 GPU 吞吐，未见对应主图数值改变。拟排除为既有机制和运行证据的解释/来源增补，交独立审查有无评价含义变化。
- #771 [Rethinking Attention v1](https://arxiv.org/html/2311.10642v1) → [v2](https://arxiv.org/html/2311.10642v2)：正文对应比较只发现作者归属/联系方式/致谢更新，不以版本号另计方法增量。#777 [MUVO v1](https://arxiv.org/html/2311.11762v1) → [v2](https://arxiv.org/html/2311.11762v2) 已重取两份完整源、正文显示正确版本；比较摘要、章节、正文段落与两张表的规范化文本未见变更，不另计机制或评价。
- [Meta 11-27 04:23:53Z（BJT 12:23:53）Research 回放](https://web.archive.org/web/20231127042353id_/https://ai.meta.com/research/)实读六个首页专题：NLLB、LLaMA、Casual Conversations v2、ArchRepair、Emergence of Maps、Online Backfilling。该页面是已有专题陈列，不是按日出版目录；所读内容没有足够窗口证据作为新材料。恢复只要同期可定日期的发表叶页或列表，不再将入口本身当待取。
- [DeepSeek-Coder #52](https://github.com/deepseek-ai/DeepSeek-Coder/pull/52)：窗内合并树的目标 CLI 文件与 11-26 BJT 首公开 PR 子对象逐字一致，两事件时钟不同但本窗未新增机制。另在 [README 原提交](https://github.com/deepseek-ai/DeepSeek-Coder/commit/93b1420ee9e4a86e0faf8d6a14e7c80fb41311cb) 的作者时钟为 `2023-11-27T21:48:38+08:00`；四个加载示例从默认精度改显式 BF16。候选为局部部署文档纠错，尚需确认提交何时公开、是否配套权重或配置变化；未跑 GPU，不采纳速度、内存或兼容性保证。

其余完整题摘中的具名待校准增量：#83 PDS 约束编辑的随机潜变量轨迹而非通用生成；#169 生成式扩散蒸馏与回放的任务连续学习代价；#170 CLIP 裁剪在小数据集下的对照边界；#270 视频动作与 RGB 建模分工；#294 预计算运动特征作为时序同步的外部输入；#360 单模态音频对 CLAP 的蒸馏目标；#374 Griffon 将输出接口统一为坐标表达；#400 CatVersion 在文本编码器 K/V 插入概念嵌入；#418 扩散表示可承载匹配，不据题摘认定通用。各项需按原题摘的实际改进和实验条件定点决策，不是最终候选。其余原榜题摘/高信号 Replacement 仍沿上节编号进行。

## 追加父子核验

| 榜位与确版 | 实读差异及作者拟议处置 |
| --- | --- |
| #604 [VISIT v1](https://arxiv.org/html/2305.13417v1) → [v2](https://arxiv.org/html/2305.13417v2#A1.F10) | 新图 10 给单次前向生成流图的示意，新图 11 加一个 GPT-2 small 正确生成案例；去除图表编号差异后，v1 已有三项机制案例、CounterFact 对照及 GPT-2 XL 的诊断图，两版表格行相同。拟不作为新机制或总体实验，可在复核时点查图 10–11 是否足以改可复现处置。 |
| #605 [Clembench v2](https://arxiv.org/html/2305.13455v2) → [v3](https://arxiv.org/html/2305.13455v3) | 两份完整 HTML 各有正确版本标记；摘要、标题、正文段落、表格规范化比较相同。拟不重复收录，校准按评测 strata 检查。 |
| #631 [Think-on-Graph v4](https://arxiv.org/html/2307.07697v4) → [v5](https://arxiv.org/html/2307.07697v5#S3.T2) | 表 1 GPT-4 `ToG-R` 的 CWQ 69.5→72.5，同表 `ToG` 是 67.6；表 2 把 69.5→72.5 标在 `ToG` 行，gain +23.5→+26.5，WebQSP 82.6 不动。标签未解决，不合并两表，也不拿 72.5 作跨方法优势。作者勘误或确版运行记录只重开 CWQ 行。 |
| #640 [MovieChat v1](https://arxiv.org/html/2307.16449v1) → [v2](https://arxiv.org/html/2307.16449v2#S5.T5) | 拟重要评价修订，不重复评分。滑窗、固定短缓存、合并长期记忆和两种问答模式在 v1 已存在。v2 增 §4 MovieChat-1K、§5 长视频评价与消融、§6 限制。表 5 使用 GPT-3.5、Claude 与人工盲评均值，同作者协议下去 MM→基础模型的完成度（Accuracy）全局 51.4→67.8、断点 38.2→50.4；两种模式任务不同，不能横向比较两个增益比例。图 1 的 224×224 无帧采样视觉部分显存数字不当作端到端服务吞吐。待核 Figure 5 缓冲消融、各方法帧预算及 §6 失败模式，再作长视频 owner 判断。 |
| #647 [Graph of Thoughts v2](https://arxiv.org/html/2308.09687v2) → [v3](https://arxiv.org/html/2308.09687v3#A2.T5) | 架构与主要排序、集合、计数和文档合并图继续存在；新增附录中可核验的提示与执行轨迹，正文 §5 补排序频次误差说明。拟归已有实验复现材料增量，不认定新的图执行算法、独立成本测量或生产边界。 |
| #796 [White-Box Transformers v1](https://arxiv.org/html/2311.13110v1) → [v2](https://arxiv.org/html/2311.13110v2#S4.T5) | 原机制与 GLUE 数值未变，表 5 明示 BERT-Medium 41M、BERT-Base 110M、crate-BERT-Base 61M。拟仅保留预算标注线索：不能把 61M 对 41M 或 110M 当同参数量，也未新增同预算对照。 |
| #800 [D3PO v1](https://arxiv.org/html/2311.13231v1) → [v2](https://arxiv.org/html/2311.13231v2) | 公式内容与表格行的规范化集合相同，证明前导句删除重复近似说明，摘要新增[官方代码仓](https://github.com/yk7333/d3po)链接。本窗足以确定 v2 的代码披露链接；未以当前仓 37 个提交反推哪份实现当时公开，若作 artifact 事件只续查原提交及同期公开依据，不重记论文方法。 |

## Cross 栏追加筛选

按同期 Cross #419–519 的学科和主题读题摘：#465 FinMe 将人物、记忆、决策组合于金融任务，完整题摘未支持超出应用域的机制；#472 将常规 KL 蒸馏用于量子分类器，未改变大模型蒸馏或部署机制；#474 回归预测器加权的稳定性不是在模型权重空间做合并；#499 高光谱成像的潜扩散先验用于特定重建线路。#497 即使统计方法一般，也不把其医学/基因组应用引入本报告，无当前模型训练/推理采用命题。#519 GPU 加速了球面/Wigner 变换，不由其特定算子规模直接推论 Transformer 并行，拟排除。医学、材料与危险内容不打开操作性证据；范围排除不靠额外追首发时刻。

- #496 [Annotation Sensitivity v1](https://arxiv.org/html/2311.14212v1) 拟准入：标注协议不是固定真值的一层 UI；随机分派五种标注工具配置后分别微调 BERT，并有跨配置的预测表现及学习曲线。续核 §3.2 数据/任务分割和 §4 样本/方差，区分训练标注变化与评测基准随后变化，只采用监督评价边界、不保存敏感标注例句。
- #516 [无显式正则的过参数化回归 PDF v1](https://arxiv.org/pdf/2311.14609v1) 拟按理论前提校准：有界输入与合适初始化、步长、训练轮数、截断估计共同约束，定理不是取消任意网络正则的指南；交互函数族的有效维度结论依赖每分量只用有限输入坐标。生成的 HTML 首页写 August 24, 2026，PDF 的作者页为 November 27, 2023，二者均不是提交/公开时间字段；确版 arXiv v1 标记和本窗 Cross 原榜约束日期。优先只用 PDF 定理 1–3，不把引言的第三方模型规模当可靠数据。

## 本窗机构写实续查

- **浪潮信息源 2.0（表外、一个家族）**：[厂署「浪潮服务器」公告的同期转存](https://gwpst.cc/sys-nd/144.html)载 BJT 11-27 17:38；[当日 17:53 的独立报道](https://www.ithome.com/0/735/345.htm)已经直接链接官方仓和技术 PDF，次晨[新华社](https://www.xinhuanet.com/2023-11/28/c_1129996373.htm)明确发布会议在前一日。官方仓 [PDF 路径履历](https://api.github.com/repos/IEIT-Yuan/Yuan-2.0/commits?path=docs%2FYuan2.0_paper.pdf&per_page=100)共 6 个对象，`db76ca38a` 为 11-27 05:54:48Z 添加，`221281761`、`221a35163`、`6c3044103` 为同日改订，次日换 arXiv 链接。实际读 [6c3044103 的 PDF](https://github.com/IEIT-Yuan/Yuan-2.0/blob/6c3044103/docs/Yuan2.0_paper.pdf)，文件 SHA-256 `e21072c76d31af4170ce23db997983cceab2282352da4c8db249eda3d1862aab`；[独立下载的 arXiv v1](https://arxiv.org/pdf/2311.15786v1) SHA-256 `fd59aff4a75be5eaffbcdc7e22e1131778f807e76ad8a8e03fafb01f823e4d31`，不是逐字相同，但 §3.1 表 1 与 §3.4 的关键数据相符。arXiv 提交 BJT 11-27 21:01:59（纽约周一），不得当作公告或用它移动仓首发；本日 CS 榜无该 ID。GitHub 仓创建 BJT 11-26 17:39:59；11-26 23:50:58 的提交写过网盘链接，不凭发布后回查的 commit 时间认定前日已经公开。HF [2B](https://huggingface.co/api/models/IEITYuan/Yuan2-2B-hf/commits/main)、[51B](https://huggingface.co/api/models/IEITYuan/Yuan2-51B-hf/commits/main)、[102B](https://huggingface.co/api/models/IEITYuan/Yuan2-102B-hf/commits/main)的可溯最早 Git 事件均 12-21，不能用 HF 反证历史网盘，也不把发布会声明算成权重下载验证。只收本日可证明的发布/技术报告。复核可优先查 11-26 是否有同时可见的原始发布事件，以及 11-27 两个确版页；不据来源间重复计家族。

- [DeepSeek-Coder 主支 `since=11-26&until=11-27`](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-26&until=2023-11-27) HTTP 200，从 `react-app.embeddedData` 的 `commitsRefRoute` 读取两个分组、三条记录、`hasNextPage=false`；`020e786` 作者/提交时钟 `2023-11-26T17:11:21+05:00` 即 BJT 11-26 20:11:21；窗内只有 13:59:23 已读 PR #52 之合并 `db4ada2`、21:48:38 BF16 README `93b1420`（两者均为 `+08:00`，作者、提交时间相等）。后者 diff 只改四个加载的示例 dtype，没有配套权重、运行默认或硬件数据；更准确的示例本身不足以提出新长期部署判断，拟作局部兼容文档高信号排除，复核时可点查实际配置变化。只关闭该仓当日分支对照，非全网时序保证。
- [ChatGLM3 主支](https://github.com/THUDM/ChatGLM3/commits/main/?since=2023-11-26&until=2023-11-27) 与 [PaddlePaddle/ERNIE `develop`](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-11-26&until=2023-11-27) 的 GitHub 网页都 HTTP 200，显式回传该日期过滤、0 个 `commitGroups`、无上一/下一页、无超时字段。只说明所查分支的已恢复切片无见，不从此恢复研究目录。REST 403 和网页空是两种不同证据。[Qwen-Audio-Chat 官方提交](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main) 实取七项，最早 `6c9a04c` `11-30T09:38:14Z`、上传 `82ddb89` `09:41:30Z` 均窗外；不据此声称 Qwen 全组零项。
- [Seed 年切片](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)无 locale header 时曾只返回计数；按新线索传 `x-tt-locale: US`、不加 locale query，HTTP 200 实返 11 个 `sub_article_list` 实体，`total=12`、`has_more=false`、`next_page_token=""`。逐项转 BJT，本窗唯一条目为 ID 27 MagicAnimate（`PublishDate=1701014400000`、链接 2311.16498；各条 `UpdateTime` 同为 2026-04-02），目录是事后记录，不是同期发布时间。作者的预印 PDF Git 时钟、arXiv 来稿与同期榜公告分开，详见[日报 §5](../../28/README.md#5-缺口与下一步)。缺的 1 条仍独立保留。Google 月档重读 12 个十一月条目，最新 11-22，仅博客无本日条目；仍缺 Publications/DeepMind 同期实体。不可互换源角色。
- **Seed 具名增量复核：** [同期事件原档](https://data.gharchive.org/2023-11-23-3.json.gz)的 `WatchEvent 33562541473` 在 11-23 03:08:59 UTC，后有 `PushEvent 33562605728` 于 03:14:35 UTC（BJT 11:14:35）公布 [head 的确版 PDF](https://raw.githubusercontent.com/magic-research/magic-animate/c0682319ff979f97fc8e028f841a041f0e2bee9c/assets/preprint/MagicAnimate.pdf)。两份 PDF 均 10 页；各自 p.7 / 表 2 同噪声、异噪声的 L1 3.13／3.03 与 FID-FVD 21.75／22.50 一致。该实证早于本窗；11-27 目录标签和后来的 arXiv 公告均不算首发。此项不改变 57 个候选，不改已签正文；请原独立方核该新增来源证据。年目录未返回的 1 条仍保留。

## 终核入口与代表排除

当前停点覆盖目标日的 12 个 CS 主题入口，同期榜至 #803，不承诺整类内容。[独立全表回执](CALIBRATION.md#交接状态)核查原清单 61 个家族；按回执调整后，36 个 New、2 个 Cross、18 个重要修订、1 个表外发布，共 57 个家族，全部进入[日报 §3](../../28/README.md#3-候选与判断)与逐项[§4](../../28/README.md#4-证据与知识整合)。#17／#56／#343 分列[归属保留](../../28/README.md#日期或资格保留)，#749 转入[具名排除](REVISIONS.md#附加高信号排除)。待非作者复核实际变更与终态。

- **有界来源已收：** arXiv 原榜三栏、OpenAI RSS 和 API 更新账两种明确切片、DeepSeek-Coder 当日主线和 #52/BF16、源 2.0 仓发布链。Google DeepMind [选择发表目录第 8 页](https://deepmind.google/research/publications/page/8/)实读过 11-29／11-27／11-23 界；第 9 页从 11-02 开始。窗内唯一选择项 [RaE](https://deepmind.google/research/publications/50575/)对应 [arXiv v1](https://arxiv.org/abs/2311.15951v1)（11-27 15:57:11Z 提交而非公告）与 [OpenReview ICLR](https://openreview.net/forum?id=Nf4Lm6fXN8)。论坛返回挑战页，[公开 notes API](https://api2.openreview.net/notes?id=Nf4Lm6fXN8) 及 edits 各 403，不能把机构索引日期判为最早首公开，也不能用后来会议版判断本次增量；作为具名外部保留。其他机构恢复条件见 [§5](../../28/README.md#5-缺口与下一步)，不把局部关闭称为全机构零。
- **主线边界的具名排除：** #8 HEViTPose、#13 TDiffDe 分别以固定姿态和遥感光谱降噪为主，不承载基础系统的新硬件/训练约束；#14 GKDE 在线学习是在每类小型密度模型之间路由，原摘要的时间/空间优势是该类在线分类预算，不迁移为基础模型持续学习结论；#27 Clustered FL 只从题摘核实在小型非 IID 联邦分类将聚类做在设备端，迭代数不是端侧净成本，没有验证本项目优化对象的直接链路；#70 DaG LLM 补韩语多任务数据和微调应用，没有隔离新机制；#89 pushforward maps 重组既有采样方法，没有本次新实验或纠错；#116 的 masked-LM 词组偏差只作局部防御范围检查，不采用提示设计；#260 的具规则 DQN 是受限环境中的样本效率，非大模型 Agent 工程，不转为现实安全结论；#306 综述只留主题地图。#20、#174、#184、#213、#347 在完整材料读到条件和反侧后已分开准入，不再留作待判。
- **安全范围排除：** New #10、#15、#18、#19、#39、#45、#54，Replacement #769、#718 只做非操作性的主题排除或防御评价核对；不得把攻击、规避、逆向或双用生物内容纳入候选、复现说明或制品。#28 与 #106 的局部领域效果不以医学或双用途例子转作能力证据。对应的通用生成理论只采用明确非生物小节。
- **版本范围：** [REVISIONS](REVISIONS.md) 列更正、评价修订并与排除并排；#604/#605/#647/#768/#771/#772/#777/#796/#800 及另外选出的具名项均有父子证据，或单独说明为何确定关闭。作者旧的“续核”文字仅保留发现过程，不是当前游标。未将当前第三方 PDF 版本时间当作当日自动事件，也未用 Catchup。
- **Books 终态：** [只读比对](EVIDENCE.md#books-只读比对与最终处置)仅说明日期保留与既有覆盖；本日不写 Ch24／Ch66，未改变其他 Books。作者不签 §6。
