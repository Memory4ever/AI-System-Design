# 2023-10-25 Daily 来源

北京时间 2023-10-24，即 UTC `[2023-10-23T16:00:00Z, 2023-10-24T16:00:00Z)`。只查 Daily 来源和具名按需触发，不触碰相邻日报，不访问暂停来源，不用 Catchup。

## 同期 arXiv 列表和首批

[14:47:35 UTC 官方榜原件](https://web.archive.org/web/20231024144735id_/https://arxiv.org/list/cs/new) HTTP 200，复核实际解码体 2,530,763 字节，SHA-256 `79e5ddb775e706a391f6f0b6730251738593db7d353008b1ac0f9ff77c87b505`。页首尾均显示 `total of 1324 entries: 1–1324`、每页最多 2000；more 不可点，另有缩为 1000 的链接而非漏页。按 DOM 连续位置实核：New for Tue, 24 Oct 23 #1–723（723，含题摘），Cross #724–795（72，含题摘），Replacements #796–1324（529，未给摘要）。回放捕获时间不是公开发布钟。公告归属以当天列表栏目日期为准，不把摘要页封面 Oct 22/23 的投递日写为公开日。

先在原榜按 LLM/基础模型、Transformer、MoE、解释与评估、视觉语言、多模态、扩散、Agent、RAG、长上下文/位置、训练稳定性/蒸馏、分片执行/显存/缓存/调度、解码/加速的同义词及直接相关题名发现，再读入选条目完整摘要与确版。New #342/#426/#461/#491/#516 取得各自 arXiv v1 PDF（37/24/11/14/16 页）并审阅，见 [正文 §§3–4](../../25/README.md#3-候选与判断)。用一次 2024 ICLR 历史 raw 导出按 `content.title.value` 精确匹配首批具名以及待核的 iCT、SpecTr 周边家族；只有 iCT 命中该会议当批（SpecTr 有不同会议论坛，不由 ICLR 查不到就推无更早稿）。尚未对全部本窗候选做此匹配或对已发现具名的新全文做完整审阅。

| 线索 | 当前处置 |
| --- | --- |
| #239 iCT [v1](https://arxiv.org/pdf/2310.14189v1) | 本窗 arXiv 首版已取 20 页，但早 ICLR [WNzy9bRDvG](https://openreview.net/forum?id=WNzy9bRDvG) 的原 raw 显示 `odate=1697213872796`（北京时间 10-14），当批 [固定附件](https://openreview.net/pdf/fe6fad62242db75fbcb857932decf47a79fd1af4.pdf)。必须先查原版的 EMA、Pseudo-Huber 与 FID 的证据是否同；不以后期定稿替代，不在这里认全球首发，也不改邻日。 |
| #707 SpecTr [v1](https://arxiv.org/pdf/2310.15141v1) | v1 25 页，§7 Table 1 可复查。存在较早外观的 [d0mGsaheuT PDF](https://openreview.net/pdf?id=d0mGsaheuT) 与 [NeurIPS 定稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/6034a661584af6c28fd97a6f23e56c0a-Paper-Conference.pdf)，前者当前 curl 403 但公开索引确有相关内容，非只有标题。两 note 论坛当前是 challenge，API1/API2 403，尚未核验前者的公开钟与正文实质差分，不把搜索引擎报出的相对年龄当发表日。 |
| #68/#138/#206/#553/#583/#626 | 分布偏移线性探针、GEMBA 评价、细粒度检索等级、陌生知识、正常属性控制、重复惩罚，已取各 arXiv v1。后批按贡献和最强反例处理，不只转写摘要。 |
| #98/#105/#371/#475/#642/#1082/#1101/#1218/#1285/#1296 | 仅从题名识别研究范围；不读取可用于攻击、规避、密码分析或其他受限机制的内容，不为覆盖扩大到学科外或技术复现。无直接项目关系的领域应用不进入审阅队列。 |

Replacement 先核具名高信号 #895、#923、#931、#961、#978、#988、#999、#1029、#1033、#1035、#1041、#1074、#1140、#1162、#1166、#1223、#1254、#1275、#1277、#1303、#1310 的公告父子版；此表是续跑重点，不把题名相关当入选或逐个开深读。47–49 章已读关于多路径 proposal law、目标边际、残差抽样与执行成本的现文，后续 SpecTr 如有当窗证据须仅核超出这些内容的差额。

## 日源首轮实取

- UTC 窗前最近 OpenAI RSS 条为 10-19 07:00Z DALL·E 3，窗后最近 10-25 07:00Z Frontier Model Forum。RSS XML 全部 1,481 条带日期记录，窗内 0，不排除此索引覆盖不到的技术渠道。
- Anthropic 最近 Wayback 可用 pointer 同为 10-23 07:22Z（实际读页，首条最新日期为 10-17、其次 10-05）；现行研究页只是后来的目录。DeepMind Pubs p8 无十月项，p9 跨 10-26/10-20；Google 10 月博客日期上从 10-20 到 10-25，现行 Pubs 2023 仍是年级入口。按具名材料核，而不据书目判某日首发。
- Meta Research 同期回放 10-22 09:44Z 实取为窗口前精选页，现行 Blog p13–15 日期不全。官方域 10-24 定点找到 HomeRobot，六月 [固定 v1](https://arxiv.org/abs/2306.11565v1)已有该模拟/真实两条评价分支；十月卡未提供独立发布的新机制说明。本窗如有具名新附件，只对其判差分；不以精选页证明全出版覆盖。
- GitHub 以指定仓 + `since=2023-10-23T16:00:00Z&until=2023-10-24T16:00:00Z` 取 `commitsRefRoute.commitGroups`，客户端按 UTC 半开区间逐条排，分页均无后页。Qwen/Qwen-VL/Qwen-Audio、DeepSeek-Coder/DeepSeek-LLM、MoonshotAI-Cookbook、ChatGLM2/ChatGLM3/CogVLM、ERNIE develop / release/v1.5 所核主支均无条目；不推断全组织隐去的历史。Z.ai release notes 是现行辅助索引，不代同期研究档。
- Seed 官方 2023 题录 `x-tt-locale: US` 取得 `total=11,has_more=false`；窗前/后 10-20 / 11-18 是数据库日期，不自动等论文公告。MiniMax 三博客和官方组织同时读取，均不返回可枚举 2023 当窗研究目录；按 §2 等官方具名证明。暂停来源保持未访问。

## 后批覆盖与早稿处置

- Qwen 补查九个官方 HF 仓的 `/api/models/Qwen/<repo>/commits/main`，7B、7B-Chat、7B-Chat-Int8、14B、14B-Chat、14B-Chat-Int4、14B-Chat-Int8、VL、VL-Chat 分别 30/36/18/30/34/36/18/33/58 条（VL-Chat 是 50+8 两页）。截到本窗 UTC 后全部为零；具名仓不能替同期全机构的公告面。
- 对十二个注册 CS 分类的 official `/list/<class>/new` 和 `recent` 查询同期 Wayback availability。实际回放的 cs.AI `new` 是 [Mon 23](https://web.archive.org/web/20231023115057id_/https://arxiv.org/list/cs.AI/new)，cs.CL `new` 是 [Wed 25](https://web.archive.org/web/20231025210046id_/https://arxiv.org/list/cs.CL/new)；cs.CV `recent` 只给 [10-26 的前 25/95](https://web.archive.org/web/20231026104908id_/https://arxiv.org/list/cs.CV/recent)。实际最近 cs.DC、LG、MA、RO、PF 的 `recent` 正文顶部仍是 Fri 20 或更早；其他指针返回过早/过晚或无快照。不把这些异日页作为分科完整证明。
- [DataCite 本窗新号登记查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2310.%2A%20AND%20registered%3A%5B2023-10-23T16%3A00%3A00Z%20TO%202023-10-24T15%3A59%3A59Z%5D) `meta.total=1476`，实际取默认每页 1,000 的第一页；直接第二页两次超时，改以 500 条页长读取第三页末 476 条，无后页。合并去重仍 1,476，与原榜交集 795，榜外 681。对榜外按注册 CS 类别及 stat.ML、语言/多模态/模型系统题名词筛，再判主题；六个命中均属其他学科（数学因果图可识别性、人群/医学、金融、遥感及领域统计等），不打开涉及生物或其他受限详情。此方法用于发现新号，不覆盖各分类未留存的旧号修订。
- 附加主题扫描以 New/Cross 的完整摘要配合架构/推理/训练关键词，并专查 prompt tuning、continual learning、低秩子空间、跨子域知识、反馈聚合、对比学习、部署工具和新视觉评估。#131/#218/#670/#679 追加标准或深入稿；#68 的预训练 GPT-2 线性探针对单个情感数据集定位分布错位，但目标域少量有标数据参与探针训练，未独立证明部署 OOD 门，不另收；#138 固定语言无关三例提取翻译错段，参考无关的系统级次序非段级真值，现有 Ch66 已要求相同分母且不采用未冻结的闭源 judge 作稳定改进；#194 工业指令评分以若干任务比较为主不能把专域 judge 关联升级为通用尺度；#265 用外记忆和模块更新知识而非同参数持续学习，不新增已有 RAG/记忆约束；#382 是 Excel 特定代码验收，当前未跨工作簿支持直接采用通用工具机制；#583 已读普通属性控制的 §§3–4/Table 1，GPT-2 medium 可同时改 PPL/命中但 Dist-2 低于 DExperts 0.55 vs 0.65，不凭两前缀代理和有限任务升通用解码或安全；#510 同分割区裁两图形成正样本仍受 SAM 区域真值和场景覆盖影响，在 ADE20K→STL10/ImageNette 有落后 MoCo，不重复收已有视觉配对支持规则。#697 为局部信号重建，不是 LLM/基础模型训练或系统方法。

### 具名早公开的精确处置

- #707 SpecTr 已实取 [10-15 07:36:09 UTC](https://web.archive.org/web/20231015073609id_/https://openreview.net/pdf?id=d0mGsaheuT) 的 18 页固定历史回放。它证明公开最迟在该捕获时刻，并不改写论坛的实际首发钟；§§4–7/Table 1 已有多候选算法及 LM1B 6M/97M 数据，v1 才明确 PaLM-2 Gecko/Bison 的墙钟和块效率，新增对照入正文。
- #239 iCT 的固定 PDF、forum attachment 均 HTTP 403；同期 Wayback 固定路径 404、availability 无档。当前 ICLR 最终版实取 20 页，不能用它证明早版与 arXiv v1 一样。恢复只认 `WNzy9bRDvG` 当批固定指针的 PDF 或可验证等内容首方副本，定点比 EMA/pseudo-Huber/FID；不准入本日、不改邻日。
- #331 O3D 也命中同批：`a01qbkxbve`，`odate=1697213872796`，固定 [匿名 PDF](https://openreview.net/pdf/f54d2dddbd15b3e5b7e598b50100f7b7ea4e251d.pdf)。固定路径与 forum attachment 各 HTTP 403，直接原版 Wayback 回放 503；10-24 availability 检索内层超时，10-16 定点重查返回空 `archived_snapshots` 且无错误。已取本日 arXiv v1 的模拟任务论文，但不以晚版重建早实现或数字；只在恢复固定当批副本时，定点比较离线轨迹如何转成模拟任务策略证据，不展开真实环境自动化。

### 具名修订结果

按同期 Replacement 位置、官方 abs 版本历史和可解释的提交时段绑定父子版，逐一取了本节和正文共 21 对固定 PDF；10 个实质修订已在 §4 保留。未以 PDF 字节数判断差异。

| 原榜位置 | 固定父子版本的边界 |
| --- | --- |
| #895 TESLA `2211.10586v2→v3` | 26 页，迁移作者代码地址、调整表前表后叙述，所核附录 Table 4 的 MTT/CIFAR-100 峰值内存对比不变，旧方法不重复收。 |
| #931 `2301.12609v2→v3` | 两个 9 页版本，新 Table 1 正式列调参数网格，DistilBERT 及 BERT 原准确率表数字保持；作者扩充「不等均匀 label smoothing」的论证，现有对照不因更明示网格而变成新机制，不拿熵当下游成功。 |
| #978 Outlier Suppression+ `2304.09145v2→v3` | 18 页，正文微字、引文和致谢变化；未发现 shift/scale 数据流或重要任务表改动。这里只排同日 v3 的增量，不重新认领早版。 |
| #1029 Look-back `2305.13477v1→v2` | 13→12 页、补项目链接/相关工作；同自动主表及分布引导消融数据，无新的选择合同。 |
| #1035 稀疏 FFN `2305.13999v1→v2` | 23→24 页，扩写 Avg-K 的施激活前后分析/分块论证及参数背景，Tables 3–4 所核 PPL/FLOP 仍相同；未发现新注意力或 MLP 机制证据。v3 投递在本批次之后，不用它代 v2。 |
| #1041 Query Rewriting `2305.14283v2→v3` | 两版 13 页，文本对比仅联系方式替换，不能把它处理成新检索协议。 |
| #1162 AgentVerse `2308.10848v2→v3` | 两版 39 页，匹配的程序可读文字差只在作者隶属编号，未新收。 |
| #1275 Theory of Mind `2310.10701v1→v2` | 两版 13 页，回读模拟评估两张主表的既有结果相同，扩写/示例不作新增机制。不采任何可能支持实害的场景操作；10-19 原证据不移。 |
| #1277 FFN `2310.10837v1→v2` | 两版 19 页对照；主表同参数/同计算结果未变，扩充前作归属。10-19 候选日期不动。 |
| #1303 AgentTuning `2310.12823v1→v2` | 同 31 页，新增隶属与实习脚注，不是新增环境或返回约束。 |
| #1310 H2O `2310.13012v1→v2` | 同 8 页；摘要撤下代码和模型统属 Apache 2.0 的泛称，正文保留工具许可说法。没有实物条款变更的证据，不推授权，也不作为新增推理机制。 |

已读注册日源和可用于当前主题的首版发现、确版分歧／反侧。外部未取部分在报告 §2/§5 分来源隔离：不要将回放缺页补成零，也勿按宽榜的全部名称开启新队列。#461 小范围补入 Ch22；其余为已有论点或报告的具体事实条件。
