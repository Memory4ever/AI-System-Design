# 2023-07-18 Daily：来源恢复与首批发现

- 作者执行：Raman（本对话）；写入只限 [当日日稿](../../18/README.md)及此目录。首批是准入校准，不是全日复核或 Books 授权。
- 窗口：北京时间 `[2023-07-17 00:00, 2023-07-18 00:00)` = UTC `[2023-07-16T16:00:00Z, 2023-07-17T16:00:00Z)`。无窗口变更，无补录其他日期。

## 同期 arXiv 公告与精确停点

[历史官方时间表](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)给出纽约周日 20:00 的名义时刻；2023-07-16 当地为 EDT，换算为 07-17 00:00 UTC、北京时间 08:00。此换算不证实实际上线分钟，也不证明单篇归属。同期原始 `/list/<subject>/new` 的回放明确标示 07-13 至 07-14 收稿、07-17 公告。后述归属以各条所在日榜分区结合精确版本为准，不把 abs 页提交时间、PDF 页眉或者聚合站日期冒充公告。

对 `arxiv.org/list/{cs,eess,stat}/new` 分别访问 Wayback CDX：首轮 `from=20230716160000&to=20230717155959&filter=statuscode:200&limit=20`；再从 `20230717000100` 起查到同一终点，`fl=timestamp,original,digest&collapse=digest&limit=12` 定位可读同期回放。仅采用实际 HTTP 200 且读到目标公告头和完整有序单页的原始回放，不用 Catchup 或现代榜单替代。以 HTML 的分区标题及 `dl/dt` 有序编号取 ID，下列指纹针对 `ordinal<TAB>arXiv-ID<LF>` 三段串接；同榜各原始 ID 唯一、跨榜未做全量归并。

| 原始回放（UTC） | New / Cross / Replace | 停点与顺序指纹 SHA-256 |
| --- | --- | --- |
| [CS 00:43:26](https://web.archive.org/web/20230717004326id_/https://arxiv.org/list/cs/new) 与 [CS 01:32:42](https://web.archive.org/web/20230717013242id_/https://arxiv.org/list/cs/new) | 238 / 32 / 130 | #1–238、#239–270、#271–400；两个页面回放的有序 ID 一致：`0fb13890d17dd36057704ca2903df7220c015ebdb448e3d4a19a10677edfa4ae` |
| [eess 01:24:35](https://web.archive.org/web/20230717012435id_/https://arxiv.org/list/eess/new) | 27 / 31 / 25 | 列表结构到 #83；`a281afe4cab7da181fbcc8084a078319129bba2d97f1fd158a439ef38e870395` |
| [stat 01:15:50](https://web.archive.org/web/20230717011550id_/https://arxiv.org/list/stat/new) | 14 / 10 / 22 | 列表结构到 #46；`8cc4f642157e605948fab9b5b5e9628432c2999743f1f24a33d2f02325ee579f` |

路由按 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA/SD`、`eess.AS`、`stat.ML` 及题名主题组织；相邻类按具体机制补位，不按主分类硬排除。实际题名预筛分四组（不区分大小写；下列为正则词组）：

- 语言模型与上下文：`large language model|foundation model|instruction tun|language model|few.shot|transformer|in.context|long.context`。
- 训练、推理与执行：`speculative|model serving|kv.cache|llm inference|gpu|tensor parallel|distributed train|quantiz|throughput|attention kernel|pipeline parallel|sparse matrix|edge.cloud`。
- 多模态与生成：`vision.language|multimodal|diffusion model|text.to.image|world model|image generation|embodied|video generat`。
- 检索与编排：`retrieval.augmented|language agent|tool use|tool learning|multi.agent|planning with language|language model as`。

词组是题名路由，不是自动入选/排除；本轮只检查下列具名题摘、版本及待核点，最远的定点样本为 CS Replace #391，未逐条过 #1–391，不能将整个榜单变成逐篇队列。主要停在首批准入而非 Target/Replace 补位闭环；eess/stat 目前只支持同期榜和后续定向补位，不支撑主题零命中。超出本次安全边界的方向不开展证据审阅。

## 机构原始入口

- OpenAI [官方 RSS](https://openai.com/news/rss.xml) 本次 HTTP 200；解析完整 XML 中 1,487 个交付条目，全部有可解析 `pubDate`，转换为 Asia/Shanghai 后窗内 0；近邻为 07-18 15:00 +08 的新闻合作和 07-20 15:00 +08 的 Custom Instructions。停止于本次交付 RSS 尾，未用它证明旧 Research 目录零遗漏。
- [Anthropic Claude 2 官方公告](https://www.anthropic.com/news/claude-2)标 07-11；[Meta Llama 2 原始公告](https://about.fb.com/news/2023/07/llama-2/)标 07-18。两者仅为相邻日期对照，未做机构全覆盖。
- OpenAI 实际从 [Research 首页](https://openai.com/research/)进入其 research index；返回的现代目录首屏不是 2023-07。Anthropic 实查 [Research](https://www.anthropic.com/research) 和 [News](https://www.anthropic.com/news) 的 HTML 首屏，前者按研究组组织，后者返回近期内容；官方域定向查询 `site:anthropic.com 2023 July 17 research Anthropic 2023 July AI Claude 2` 定位到 07-11 公告，不作为无遗漏依据。两站停在定向入口，待旧目录或同期归档。
- Google 查 [DeepMind News 第 11 页](https://deepmind.google/blog/page/11/)从 08 月以下到 06 月以上的 5 条 07 月卡片（列表仅标月份）；另实查 [Google Research Publications](https://research.google/pubs/)，前台可见 2023 年 facet 为 830、默认只渲染 15 条跨年发布，未见日级筛选。官方域日期检索分别用 `site:deepmind.google/research 2023 July 17 DeepMind publication research blog` 和 `site:research.google/pubs 2023 July 17 Google Research language model`，打开关系最直接的 [07-13 Symbol tuning](https://research.google/blog/symbol-tuning-improves-in-context-learning-in-language-models/)及 [07-20 DeepMind ICML](https://deepmind.google/blog/google-deepmind-research-at-icml-2023/)作对照；不将这组样本当 Google 出版覆盖。
- 仓库补核按默认分支 API `since=2023-07-16T16:00:00Z&until=2023-07-17T15:59:59Z&per_page=100` 取单页项并以 committer UTC 时间定位。ChatGLM-6B 与 PaddlePaddle/ERNIE 返回 0；ChatGLM2-6B 返回 3：[03:41:23Z](https://github.com/zai-org/ChatGLM2-6B/commit/6c6a93d0c60ed83fb48d7f0355f157a9f5a52954)只改 Gradio 演示文档，[07:36:25Z](https://github.com/zai-org/ChatGLM2-6B/commit/f6436ad8f5c15251aaa2a2cb81322ff7039b276a)和[09:06:10Z 合并](https://github.com/zai-org/ChatGLM2-6B/commit/738e015cac96a11bcb7c5f281d8cd716fea94c3b)是同一双语 README 链接，非两次发布。第三方 [ChatGLM2-TPU](https://github.com/sophgo/ChatGLM2-TPU)现行首页可访问，仓元数据、release 和用于日期隔离的 commits API 均 403；不采用现代 README 性能值代替同期条件。QwenLM/Qwen、deepseek-ai/DeepSeek-Coder、XiaomiMiMo/MiMo 这三个所查仓元数据分别标 2023-08-03、2023-10-20、2025-04-26 创建，均不单独证明机构历史不适用。
- Seed [英语目录](https://seed.bytedance.com/en/public_papers)与[中文目录](https://seed.bytedance.com/zh/public_papers)均实取 HTTP 200，服务器 `window._ROUTER_DATA.loaderData` 英中首页均 20/266。英语用 `?offset={0,20,…,260}&limit=20` 逐页实取全 14 页；`page=14` 和 `page=14&pageSize=20` 实测仍只是首页，不计。只读 `ArticleMeta.ArticleID` 与 `PublishDate`，不拉出无关方向内容；266 个唯一标识，末页 6 条且 `has_more=false`。换算 Asia/Shanghai 后窗口纳入 0 条，有 2023-06-13 和 2023-08-28 相邻记录。结论只覆盖此目录交付内容，不等价于历史博客全量。
- Wayback CDX 对 OpenAI Research/Blog、Anthropic `/index`、Meta Research 用 07-16～07-19、状态 200、`limit=4` 定点；OpenAI 最近 Research/Blog 快照在 07-17 23:39:06Z / 23:29:10Z（北京时间 07-18），回放超时。Anthropic 两个域名的 `/index` 返回空 CDX；未拿空索引证明无发布。Meta [07-17 12:42:53Z](https://web.archive.org/web/20230717124253id_/https://ai.meta.com/research/)回放原始和普通样式分别超时，存在快照索引不算正文。Google DeepMind 7 月五卡逐页日期为 11/17/20/21/28，17 日的 [CoDoC 官博](https://deepmind.google/blog/codoc-developing-reliable-ai-tools-for-healthcare/)与[出版方](https://www.nature.com/articles/s41591-023-02437-x)原始日期相同，仅计入已定位的来源，临床研究不进一步纳入本轮。
- 百度[千帆官方更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)从 2023 年 7 月标题读到 6 月标题：明确日期为 25/27/28 日，另有仅 7 月的 ERNIE Lite 输入与首字符服务升级。以 `"ERNIE Lite" "最大输入6K" 2023 7月 百度`、`"ERNIE Lite" "首字符返回" "2023" 7月` 定点复核，仅恢复原同月记载，后发服务/API 说明不能据型号相同充当精确日发布。按 §5 保留。

## 首批非作者校准

以 CS 当次序号定位；表中的 UTC 时间是版本提交/更新，不是报道日期。三项入选是作者准入判断，证据深度和 Books 均待后续。对这些家族按题名/精确 ID 定点查同事件及本月已有报告；正项的入选依据是目标日官方 New 当次分区与确版原件，不从单个 metadata 字段推全网首公开。

| 当次位置与原件 | 日期链、准入及待校准边界 |
| --- | --- |
| New #43 [P-Former v1](https://arxiv.org/abs/2307.07063v1)；[PDF](https://arxiv.org/pdf/2307.07063v1) | 提交 07-13 21:08:15Z → 07-17 New。拟 6 分（2/2/2），Ch23 `MULTIMODAL-REPRESENTATION`。§3.1/3.3、图 2–3、表 4：文本先学低长度软提示，再给视觉桥加训练目标；不意味着无配对数据或跨规模同预算。后发会议材料不替代 v1。 |
| New #80 [LLM-R v1](https://arxiv.org/abs/2307.07164v1)；[PDF](https://arxiv.org/pdf/2307.07164v1) | 提交 07-14 05:23:08Z → 07-17 New。拟 6 分（2/2/2），Ch74 `AGENT-PROMPT`，因变化是示例选择的目标而非检索服务。§4.1–4.3、表 2–3：用单示例给答案带来的条件似然生成监督，再经奖励排序蒸馏为双塔，后续可迭代取样；不先宣称跨域普遍改进或端到端提速。 |
| New #158 [PiTL v1](https://arxiv.org/abs/2307.07341v1)；[PDF](https://arxiv.org/pdf/2307.07341v1) | 提交 07-14 13:43:04Z → 07-17 New；[同名 SIGIR 出版记录](https://api.crossref.org/works/10.1145/3539618.3592038)正式在线日期 07-18、无具体时刻。拟 5 分（2/1/2），Ch27 `TRAIN-DATA`。§2、§3.2–3.3、表 2–3：以现有类别标签产生类别级描述，不把类别知识称为逐图人工标注；比较时保留文本来源、初始化及预训练/微调配对量。 |
| New #16 [Bengali Fake News v1](https://arxiv.org/abs/2307.06979v1) | 提交 07-13 14:50:55Z → 07-17 New。排除：题摘回答 Bengali 分类中数据扩充或摘要输入的应用比较，没有新的固定长度机制、上下文组织或可定位的训练/系统约束。排除不基于语言或样本规模。 |
| Cross #253 [Decentralized Information v1](https://arxiv.org/abs/2307.07150v1) | 提交 07-14 04:27:56Z → 当次 Cross。排除：题摘关注有限时域分散信息控制中共享对称策略的结构，不给可归入本项目的模型驱动编排机制，不能由 “Multi-Agent” 词形代替。 |
| Replace #386 [SPP v1](https://arxiv.org/pdf/2307.05300v1) → [v2](https://arxiv.org/pdf/2307.05300v2) | v2 提交 07-14 09:38:40Z → 07-17 Replace；[既有日报](../../13/README.md)收过 v1。逐版 PDF 布局文本比较：版本戳外，游戏任务段落纠正表 5 为表 3，表 3 原行和结果没变；未见支持重新评分的设计增量。 |

请非作者定点验证：① 公告头、三段计数及两个页面的 CS 有序一致，来源窗未错用 PDF/abs 日期；② 三个 v1 的准入、评分和 owner，尤其较窄的 #158 是否达到 5；③ 审阅 3 个排除理由，尤其 #386 的实际版差；④ 只对检查过的范围在本目录写回经过及问题，不代签全日 §6，不写共享文件。若发现共同遗漏模式，说明需要扩查的主题桶或分区。

协调者已写 [FIRST_BATCH_INDEPENDENT.md](FIRST_BATCH_INDEPENDENT.md)，实际复核结论为 3 项准入、3 项代表排除，另含 #221 公开链的定点核查；复用，不重派、不重做。

## 后批版差与恢复

- #221 [Population Expansion v1](https://arxiv.org/abs/2307.07477v1) 是当次 New，提交于 07-14 16:59:08Z；[Apple 官方](https://machinelearning.apple.com/research/population-expansion)仅标月份，[workshop PDF](https://openreview.net/pdf?id=85xH9cdmOh)有同事件原件、尚无可证首次公开日期。[论坛](https://openreview.net/forum?id=85xH9cdmOh)触发验证，`api.openreview.net/notes?id=85xH9cdmOh` 和 `api2.openreview.net/notes?id=85xH9cdmOh` 均 403。恢复从有日期的公开 workshop 快照或含公开时间的原始元数据开始。若属本日，再看 v1 §3.1 图 1 的分析估算、§3.2 与 §4 表 1 的模型效果，不当成线上实测或通用保证。本阶段留 §5，不进候选。
- Replace #391 [TinyissimoYOLO v1](https://arxiv.org/pdf/2307.05999v1) → [v2](https://arxiv.org/pdf/2307.05999v2)：比较完整 13 页的 `pdftotext -layout` 输出及同设置 120 dpi 的逐页 PNG。p2–13 文件逐页同一；p1 的 1020×1320 像素画布上差异只在 x=[30,53)、y=[485,672) 左侧版本戳区，文字也只改该戳。两版的版面比较均用同一 Poppler 环境；不据此断言 PDF 文件字节或不可见元数据相同。判定不实质，排除的是当次修订，不是用非 LLM 理由排除 Edge 机制。
- New #146 [KG-to-text v1](https://arxiv.org/abs/2307.07312v1)：提交 07-14 12:45:03Z，07-17 同期 New；[同题后续 ACL 正式记录](https://aclanthology.org/2023.mmnlg-1.5/)为 2023-09，不替代 v1。标准证据已进 §4，保留表 3 由作者重新标注而非共享众包真值。
- New #223 [Multimodal Distillation v1](https://arxiv.org/abs/2307.07483v1)：提交 07-14 17:07:32Z，07-17 同期 New；[ICCV 出版方记录](https://api.crossref.org/works/10.1109/ICCV51070.2023.00481)正式刊期为 2023-10，[作者代码仓元数据](https://api.github.com/repos/gorjanradevski/multimodal-distillation)的创建为 07-18 08:55:45Z，不把仓创建时间当首次公开。§3.2、§4.2–4.3 和表 5/图 5 已读，保留弱教师反例。
- New #211 [TSNet-SAC v1](https://arxiv.org/pdf/2307.07445v1)（同 eess #58）按边端纳入筛选，不以非自回归排除。v1 页提交标 06-16，但目标榜为 07-17 New；§IV.B、D 是对预测标签的准确率/拟合及固定仿真效用，表 II 的最优并非每个终端数量都由 TSNet 获得，图 5–6 的参数开销分界也随合成场景。重复启发式换前向决策是实在的局部实现，未给真实硬件服务与质量的可迁移边界；暂不进正项，后批复核可核此局部性判断。
- 增量窄词扫 CS #400/eess #83/stat #46 榜尾：以四个主题核心词补 `task scheduling|edge (computing|system)|low.latency|context length|distributed training|action recognition|graph.to.text|massively parallel|large.scale train`，标题路由跳过超授权方向。eess 中 #58/#61/#77/#82 和 CS #211/#284/#368/#391 同 ID，不另计家族；stat 该组窄词没有入列，非 stat 全主题零命中。
- New #88 [Safe DreamerV3 v1](https://arxiv.org/pdf/2307.07176v1)：提交 07-14 06:00:08Z，目标日 CS New；[ICLR 2024 正式稿](https://proceedings.iclr.cc/paper_files/paper/2024/file/ece182f93af26c64187ba3f7dfd4309a-Paper-Conference.pdf)是后证，不移植命名、方案或结果。确版 §4.1–4.3/图 2、§6.1–6.3/图 4–5、§7 局限支持受模拟协议约束的回报/代价分离，进 §4。
- New #79 [Drive Like a Human v1](https://arxiv.org/pdf/2307.07162v1)：§4/图 7 用人类反例形成案例卡，再在相似情形回用，确有清楚数据流；该证据仍是一组案例而非可比的闭环记忆收益、失败率和运行成本，未证实相对普通反馈/检索有新的可迁移约束，暂不入。不能把例子改写成现实驾驶操作或安全保证。
- eess New #16 [FPGA 案例 v1](https://arxiv.org/pdf/2307.07319v1)：§III 查生成代码和测试台的代表错误；§IV.C–E 是逐级给示例的 FFT、有限范围仿真与 IP 输出比对。可证明一个受测案例经人工拆分和验证可行，不支持普遍生产力、软件代理或新的模型系统机制；暂不入。未使用它的技术内容作其他系统操作。
- Replace #284 [BARGAIN-MATCH v1](https://arxiv.org/pdf/2203.14064v1) → [v2](https://arxiv.org/pdf/2203.14064v2)（同 eess #61）：p8 在 §4 资源和问题约束处跳到文献，交付 10 页，没有 v1 的实验与结论段（v1 为 18 页）。是实质的证据撤失信号，不能把 abstract 概述、旧 v1 或后来 v3 的结果填回本窗；§5 保留定点取证，当前不支持正项。
- Replace #330 [ICL-D3IE v2](https://arxiv.org/pdf/2303.05063v2) → [v3](https://arxiv.org/pdf/2303.05063v3)：版间核 §3.4–3.6、实验主表和图 4/5 邻文，主要是版面跨页、符号及引用格式变化，hard/layout/format 三类、迭代更新、主要 F1 对照未见设计差额；不据此宣称模板文件逐字节相同。
- Replace #332 [CCDM v3](https://arxiv.org/pdf/2303.08888v3) → [v4](https://arxiv.org/pdf/2303.08888v4)：抽取 v3 时式 (7) 的逐元素乘号缺失，但同页同区渲染显示两版都有 `⊙`；表 2 的标记由 X 抽为勾，表注两版都定义对应监督预训练，数值不变。KL 分隔符的文本抽取变化不等于条件分布变动；未见新机制，排除当次重新采用。
- Replace #352 [Visual Metaphors v1](https://arxiv.org/pdf/2305.14724v1) → [v2](https://arxiv.org/pdf/2305.14724v2)：§4 仍是三位专业画师、100 个文本，表 3/4 同比较；表 5 图例换页和 LMM/LLM 拼写统一，不是新增用户试验；v2 专业画师一段反而出现引用占位符，不宜当证据增强。Replace #368 [MDAT v2](https://arxiv.org/pdf/2306.13804v2) → [v3](https://arxiv.org/pdf/2306.13804v3) 布局抽取差异只在首页戳和摘要行移动，方法与结果文字无差；不据此断言全版图片相同。两项均无从支持本日新贡献。
- 第三轮题名补位到同一榜尾，补 `GPU|sparse matrix|kernel fusion|compilation|serving|caching|offload|mixed precision|low rank|distillation|contrastive learning|speech recognition|few shot|zero shot|efficient attention` 同义词。重点查 CS #130/#144/#176/#185/#254/#387/#390；#130、#254、#390 分别与 eess #42、#10、#81 同家族，stat 该组没有得到新定点，不声称全学科零发布。
- New #130 [Replay to Remember v1](https://arxiv.org/abs/2307.07280v1)，07-14 11:20:22Z 提交；[Springer 正式在线](https://link.springer.com/chapter/10.1007/978-3-031-44195-0_40)为 2023-09-22。用 v1 §3.3、§4.2、表 3 的两域 WER 分层看正反例，不把不同冻结层或不同模型当同一消融。
- New #144 [C3 v1](https://arxiv.org/abs/2307.07306v1)，07-14 12:30:41Z 提交；§4、§5.3–5.4 表 3 与图 6 区分实际聚合和任一采样成功，同一实验无需外推到真实数据库操作。
- New #176 [Composition-contrastive v1](https://arxiv.org/abs/2307.07380v1)虽然是 07-17 的 arXiv New，[ACL 当年官方节目](https://virtual2023.aclweb.org/paper_P4899.html)同题同作者报告安排在 07-10 15:00–16:30 UTC，并有[会议正式原件](https://aclanthology.org/2023.acl-long.882/)。按更早同事件排除本窗首发，不移窗、不补旧日期。
- New #185 [SHIP v1](https://arxiv.org/abs/2307.07397v1)，07-14 15:15:45Z 提交；§3/图 1，§4.2 表 1–2 留未见类受益和已见类退步的同一对照。不把它混成 #158 的文本配对。
- Cross #254 / eess New #10 [Mega-TTS 2 v1](https://arxiv.org/abs/2307.07218v1)，07-14 08:21:25Z 提交。源归 eess New，CS 不另计；论文 v1 署浙江大学和字节跳动，不从作者单位推断某个 Seed 网站发布。v1 §3.1–3.3、§4.2–4.3 表 3–4；后续版本标题不同，按本窗精确原件。
- Replace #387 [ReLoRA v1](https://arxiv.org/pdf/2307.05695v1) → [v2](https://arxiv.org/pdf/2307.05695v2)，目标日修订对应 07-13 19:31:52Z 提交。图 2 纵轴由 Learning Rate 改称 Learning Rate Multiplier；图注明确重启 warmup 的原意未改，表 3 删除全为 × 的 High LR 栏，困惑度各行不变，更新公式未变。仅为当次展示澄清，不重收旧机制、不采用后来的模型尺度。
- Replace #390 [LR-MoE v1](https://arxiv.org/pdf/2307.05956v1) → [v2](https://arxiv.org/pdf/2307.05956v2)；eess #81 同家族，[既有 07-14 日稿](../../14/README.md)已处理本窗前 v1。方法、路由对照、MER 与 FLOP 对照未见变化；相关工作新增文献、正文引用号顺移，不能从版本号重收。
- Apple [SSDNeRF 07-17 策展条目](https://machinelearning.apple.com/research/single-stage-diffusion)另有同题[四月 arXiv v1](https://arxiv.org/abs/2304.06714v1)，未找到该 Apple 条目带来的独立新版本；不改归属，不和 #221 混算，也不重查 #221。
- 机构阶段新增逐入口实际停点见 §2；通义千问、GLM 和文心原始记录足以确认历史适用，但不是当日发布证明。保持暂停源不访问；未触发全站/跨频率补扫。
