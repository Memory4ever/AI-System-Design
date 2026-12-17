# 09-05 Daily：arXiv 分栏恢复与后批筛选

核查：2026-12-12 11:21～11:30 +08:00。目标仍为北京时间 2023-09-04；[上一轮记录](DISCOVERY.md)的日期导航、首批准入和已有效的单篇证据继续沿用。

## 原站日榜与存档边界

| 路径 | 实际结果 | 能支持到哪里 |
| --- | --- | --- |
| [cs.PL 同期原 HTML](https://web.archive.org/web/20230908131224id_/https://arxiv.org/list/cs.PL/recent) | 复读 09-04 H3 至下一组：`2309.00192` 的 primary 为 cs.PL；`2309.00608` 条目标 `cross-list from cs.SE`，`2309.00595` 标 `cross-list from cs.DC` | 两条 Cross 是原站逐条明示，不只是根据当前分类推断。主分类行不含 Replacement 事件标签；不能恢复完整 `new` 分栏或推其他分类。 |
| [cs.AR 同期原 HTML](https://web.archive.org/web/20230908130346id_/https://arxiv.org/list/cs.AR/recent) | 实读 `00304`、`00181` 两行的 primary 都为 cs.AR，无逐条 Cross 标记 | 只确认该 `recent` 分组的条目及主类；不以此作 Replace 的零命中。此前恢复的 PF/MA 正文仍有效，本轮个别重放 TLS 失败，未新增其逐条事件类型。 |
| Wayback [索引](https://archive.org/wayback/available)的选页变体 | 对 `cs/CL/LG/AI/CV/RO/IR` 的已知偏移 `861/147/505/311/237/105/37` 分别查 `pastweek?skip=...&show=50/100`、`recent?skip=0&show=1000`；14 个目标偏移查询无快照，首页大页仅返回 2024/25 或无快照；`cs/new?show=2000` 最近为 2025。查 `www/export/xxx.lanl.gov` 的 `cs/new`，最近分别为原站 09-06、2023-06-10、无匹配；宽 CDX 请求另外遇 TLS 失败。 | 缺的是目标日正文，不是没见过目标日页码。TLS 失败不是无存档证据。 |
| 历史官方 RSS：`http://export.arxiv.org/rss/<分类>` | 对 `cs` 和 12 个注册分类查 09-05 08:00 UTC 附近最近快照，全部落 09-08；实际解包 [cs.CL](https://web.archive.org/web/20230908130955id_/http://export.arxiv.org/rss/cs.CL)、[cs.LG](https://web.archive.org/web/20230908131613id_/http://export.arxiv.org/rss/cs.LG)，频道原字段均为 `2023-09-07T20:30:00-05:00`，条目为另一批。另试 `arxiv.org/rss/cs.CL,LG,CV,AI,DC` 无快照，`rss.arxiv.org` 的 CL/CV 最近是 2024-02-05。 | 保留 RSS 自身时区字段，不把较晚捕获或新版 RSS 的事件协议追认成 2023 目标批。 |
| [Arquivo.pt](https://arquivo.pt/textsearch) 与 [Common Crawl 索引时段](https://index.commoncrawl.org/collinfo.json) | Arquivo `versionHistory` 用原站 `cs/new,recent`、`CL/LG/CV/new` 和 `export.../rss/cs.CL`，限定 09-04～09-08，六项均返回 0。Common Crawl 邻近抓取到 2023-06-11、再从 09-21 开始，无能含该批的同期轮次。 | 辅助存档未恢复，不替代官方批次。SciRate `cs/CL/LG/CV/AI?date=2023-09-04&range=1` 全部 HTTP 403，亦不据此报无命中。 |
| [arXiv Advanced Search](https://arxiv.org/search/advanced) | 官网把 Announcement date 限到年/月，按该字段排序用的是 v1 公告年月。 | 不能通过日精度参数找旧版公告。 |

重开条件：带批次日期、分页边界和事件类型的官方 `/new` 网页、同期原版 RSS/订阅邮件，或 arXiv 能给出的该批公告导出。优先用现存目标页码接 `cs/CL/LG/AI/CV/RO/IR`，给 `cs.DC` 找可覆盖该日的原件；对于已恢复小类，只补缺的分栏事件类型，不重复扫已保留正文。arXiv 的[公告记录设计](https://github.com/arXiv/arxiv-canonical#announcement-listings)说明可向源方请求哪些字段，不代表相应历史接口已公开可取。未取得的分栏不用于覆盖、候选归属或 Books。

## 官方 OAI 只作有界补检

[实查 XML](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXivRaw&from=2023-09-04&until=2023-09-04)：`set=cs`、`metadataPrefix=arXivRaw`、两端均为 `2023-09-04`，单个响应 272 条、无 `resumptionToken`；取与注册 12 分类交集后 200 条，其中 84 条有多条 version 元素。数量是当前元数据命中，不是 09-04 的 200 篇新文章或 84 个 Replacement。原始边界只用于同主题补检；以标题与必要题摘找 LLM、视觉语言/三维生成、训练通信与资源、GPU 推理、Agent 及评价，不将 272 条纳入逐项关闭队列。

[官方 OAI 说明](https://info.arxiv.org/help/oa/index.html)明确只暴露当前记录，`datestamp` 可由批量或行政更新改写。反查证实完整性无法恢复：已独立限定本窗的 YaRN、RLAIF、LCBM、Repilot、Baseline Defenses 都不在这个响应，Point-Bind 在；[00614 Current GetRecord](https://oaipmh.arxiv.org/oai?verb=GetRecord&metadataPrefix=arXivRaw&identifier=oai:arXiv.org:2309.00614) 的记录 `datestamp` 是 09-06，而 v1/v2 的 `date` 分别为 09-01 17:59:44 UTC、09-04 17:47:36 UTC，正好与投稿史一致，不能当作公告日期。另查 [Druskat 版本日期集](https://zenodo.org/records/11184477)的生成依据为 [arXivRaw OAI 工作流](https://zenodo.org/records/11091617)，不是独立的日榜存档；不再用它为修订日期背书。

### Replacement／撤回的具名恢复位点

下表是与正文主题有关的 OAI 命中。比对精确前后版的标题、完整摘要及作者备注；不足以声称全文等价。版本 `date` 是 UTC 投稿字段；多数落周四 14:00 EDT 到周五 14:00 EDT 的常规批门，仍缺本批逐条公告或等价证据。旧根 DOI 的登记不证明新版本公开。

| 材料（确版） | 实际差额、处置及重开点 |
| --- | --- |
| [2305.07795v2](https://arxiv.org/abs/2305.07795v2)，09-01 13:44:14 UTC | **已确认官方撤回。** 摘要仍在但 v2 无 PDF，作者注明拟改方法后另投。不列候选、不评分、不用于 Books；独立复核应验撤回排除。缺当天撤回公告行只限制事件归属，不改变排除。 |
| [2003.06307v2](https://arxiv.org/abs/2003.06307v2)，09-01 11:18:38 UTC | 已对确版证实新增统一实验，不能据其准确率认定端到端通信或训练时间改善；当窗修订公告仍是外部缺件。见[确版与归期续核](#两条修订的确版与归期)。 |
| [2306.15245v3](https://arxiv.org/abs/2306.15245v3)，09-01 16:11:40 UTC | [v2](https://arxiv.org/abs/2306.15245v2)和 v3 均写 `Updated Results`，摘要的 FED 平均 Spearman 相对提升从 60.5% 改为 62.6%。这是实际结果差额，但原因与评估分母未解；定位 v3 结果表、同版代码或作者更正与公告行。 |
| [2304.13301v2](https://arxiv.org/abs/2304.13301v2)，08-31 15:24:36 UTC | 骨架检索、表列过滤和失败回退均见 v1；v2 有匹配权重调整、配置与消融披露变化，但未证重要机制更新，且 Spider-DK 的 TS 报告口径冲突。不因标题改写加入本窗；修订日未定，不为这个排除继续扫档。见[确版与归期续核](#两条修订的确版与归期)。 |
| [2304.09781v2](https://arxiv.org/abs/2304.09781v2)，08-31 22:23:59 UTC；[2306.07881v2](https://arxiv.org/abs/2306.07881v2)，09-01 11:09:36 UTC | 摘要改写，混合质量/GPU 分区、viewset 多视角联合去噪的核心已经见于前版；不能由改写推出新的能耗/SLA 或 3D 几何条件。若恢复当日公告，分别对照方法、训练/评价或 SLA 约束，不重审根稿。 |
| [2301.12865v3](https://arxiv.org/abs/2301.12865v3)，09-01 01:56:36 UTC；[2302.08468v3](https://arxiv.org/abs/2302.08468v3)，09-01 17:37:42 UTC | SMDP batching 的延时—功率建模、LEVER 的执行结果验证均见于前版，题摘和备注未变。是与条件相关的检索线索，非已证重要更新；有原公告/更正时只查其版本差额，不重列首次公开。 |
| [2306.11702v2](https://arxiv.org/abs/2306.11702v2)、[2306.16805v2](https://arxiv.org/abs/2306.16805v2)、[2303.11277v2](https://arxiv.org/abs/2303.11277v2)、[2308.00442v2](https://arxiv.org/abs/2308.00442v2)、[2306.09995v2](https://arxiv.org/abs/2306.09995v2) | LLM 数据整理、CLIP 图文生成、模型拼接、视觉线性注意力和多目标偏好 RL 的题摘与前版比较没有新中心命题；后两篇备注新增会议信息。保持为有界补查命中，不把接受通知当作研究增量，不推断正文没有变化。 |

必要外部缺件是上述事件的日期／类型原件，以 C-PMI 与分布式训练综述的实际差额优先级最高；缺件前不进入日期列或被用作正面证据。

## 后批 v1：日期和准入

下表记录本轮正文候选的日期回执。每行的精确 [DataCite](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 条目均为 `findable`、`arxiv.content`。v1 投稿落同一周四至周五批门，使用 [官方规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)的下界 09-04 08:00 BJT；所列 UTC `registered` 加八小时均仍落 09-04，上界晚于下界。此处只证明 arXiv v1 公告日；代表性先前正文信号另列。正式后刊和后续版本不得代替 v1。

| 精确 v1 | 投稿（09-01 UTC） | DOI 登记（09-04 UTC） | 本轮准入边界 |
| --- | --- | --- | --- |
| [00215](https://arxiv.org/abs/2309.00215) | 02:19:41 | [01:09:42.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00215) | Ch66：全对象的 proposal 分数可能和下游语言任务错位；以文本相关对象筛选 GT 后检验一致性。不是通用替代所有检测指标。单版根页即 v1；正式 WACV 2024 不回填。 |
| [00230](https://arxiv.org/abs/2309.00230v1) | 03:19:53 | [01:10:03.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00230) | Ch79：由动作模板动作表变为逐词生成动作，再消费细粒度反馈；检验词组合并非已证明可执行工具调用。之后 LREC-COLING 增补不可混入。 |
| [00237](https://arxiv.org/abs/2309.00237v1) | 04:01:20 | [01:10:13.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00237) | Ch27：以合成笔记替代不可出域真记录的有限对照。仅研究训练数据替代的系统边界，不作临床使用或隐私证明；须读 v1 对照，不能借 ACL 2024 定稿。 |
| [00363](https://arxiv.org/abs/2309.00363v1) | 09:40:36 | [01:13:08.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00363) | Ch30：对既有 Offsite-Tuning 的联邦化及其预算／质量代价。v1 §6.2–6.3 区分通信、GPU 占用、受测压缩率与适配器规模；数据不出域、客户端不持完整权重不是隐私证明。 |
| [00398](https://arxiv.org/abs/2309.00398v1) | 11:14:43 | [01:13:57.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00398) | Ch24：参考首帧固定外观条件，视频 latent 去噪处理时序；真首帧训练和生成首帧推理的分布差需要保留。当前项目页无反向首公开证据；v2 投稿在 09-07。 |
| [00608](https://arxiv.org/abs/2309.00608v1) | 17:54:14 | [01:18:47.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00608) | Ch20：编程补全器进入生成时约束而非只做事后过滤；在相同生成预算下比较补丁有效与语义正确。保留 cs.PL 明示 Cross，和该论文 v1 只算一个家族；不提供利用开发细节。 |
| [00610](https://arxiv.org/abs/2309.00610v1) | 17:57:02 | [01:18:50.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00610) | Ch24：城市生成把实例与背景分给不同场参数，检验局部编辑与一致性而非环境动态。作者[演示页](https://www.youtube.com/watch?v=te4zinLTYz0)表面标 09-03；原 HTML 的 `publishDate/uploadDate=2023-09-03T17:06:46-07:00` 均为北京 09-04 08:06:46，不构成前日正文。 |
| [00613](https://arxiv.org/abs/2309.00613v1) | 17:59:29 | [01:18:54.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00613) | Ch24：在同一编辑序列中维护 latent 条件并调局部/全局影响；证据必须区分指令成功、背景保持和多次编辑漂移。 |
| [00614](https://arxiv.org/abs/2309.00614v1) | 17:59:44 | [01:18:56.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00614) | Ch72：防御评估比较不同威胁假设下的过滤、预处理和训练及其质量代价；因安全信号深入，不复现攻击。v2 摘要的外推措辞确有变化，但其投稿为北京 09-05 01:47:36，本窗不追认 v2 公告。 |
| [00616](https://arxiv.org/abs/2309.00616v1) | 17:59:56 | [01:18:58.000Z](https://api.datacite.org/dois/10.48550/arXiv.2309.00616) | Ch23：用合成 2D 视图与 3D mask 映射复用视觉语言模型，不要求同步实拍。检查遮挡、proposal 质量和模块交换，不能借 [作者原仓](https://github.com/skimslozo/OpenIns3D) 2024 年修订及新增评测。 |

其他明确相关的日期／身份边界：

- [FaST-GShare v1](https://arxiv.org/abs/2309.00558v1) 的 arXiv v1 可以限定本窗，不能据此首发：作者机构 [TUM 论文原记录](https://portal.fis.tum.de/en/publications/fast-gshare-enabling-efficient-spatio-temporal-gpu-sharing-in-ser/)及 [ACM DOI 的 Crossref 原字段](https://api.crossref.org/works/10.1145/3605573.3605638)给同技术正文的 `published-print=2023-08-07`，另有 `published-online=2023-09-13`。保留这两个出版口径，不把线上日期覆盖较早印刷发表，不在本窗重复收首发；仅有明示新技术差额或可核对的首次公开纠正才重开。
- [2309.00254v1](https://arxiv.org/abs/2309.00254v1) 有[同题、同核心的 ICML 2023 workshop 原稿](https://openreview.net/pdf?id=d3LYgvc5da)。[08-16 截存的 workshop 官方主页](https://web.archive.org/web/20230816160856id_/https://advml-frontier.github.io/)确认 07-28 活动和接受论文公开计划，未在该页找到这篇题名、作者或 PDF ID；OpenReview 论坛/API 的公开日期未读到（人机检查/403）。恢复带公开时间、指向此稿的论坛记录或 workshop 索引；未消解前不入本窗安全证据，仍须独立复核排除保留。
- [Point-Bind v1](https://arxiv.org/abs/2309.00615v1) 的[作者原仓](https://github.com/ZiyuGuo99/Point-Bind_Point-LLM/#news)区分 May 20 推理代码与 Sep 4 的 arXiv 论文；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.00615)登记 09-04 01:18:57.000Z、v1 投稿 09-01 17:59:47 UTC。新发现原仓 [PDF 路径历史](https://github.com/ZiyuGuo99/Point-Bind_Point-LLM/commits/main/Point-Bind%20%26%20Point-LLM.pdf)中 [`e9e7320` PDF](https://raw.githubusercontent.com/ZiyuGuo99/Point-Bind_Point-LLM/e9e73208687344c9d3624c904bcb4515b04c7b37/Point-Bind%20%26%20Point-LLM.pdf) 和 [`84ba03b` PDF](https://raw.githubusercontent.com/ZiyuGuo99/Point-Bind_Point-LLM/84ba03bdd04bf567db88541ea655051ad0d62ecd/Point-Bind%20%26%20Point-LLM.pdf) 对应 author/committer 日期分别为 09-01 12:56:06、09-03 00:26:50 +08:00。两份分别为 13 页、14 页，哈希都不同于 arXiv v1；已比正文，均包含 Point-Bind、同一 ModelNet40 四方向检索表及编码器/投影消融，属于同核心早稿线索，不只是文件名或演示。仓库和主支 PDF 路径最接近的 Wayback 样本分别在 09-09 和 10-19，只证后续已可见。关键缺件收窄到含同版正文的早期公共快照、带日期的正文发布或能绑定该路径的公开推送，不把 Git 自报时间当首公开日，也不把当日 arXiv 上架当已确定首公开。
- [Large-Scale Public Data Improves Differentially Private Image Generation Quality](https://arxiv.org/abs/2309.00008) 是本次 OAI 发现的长审核具名条目，讨论公开数据如何改变 DP 图像训练取舍。唯一 v1 提交为 08-04 06:03:28 UTC，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.00008)为 09-04 01:04:56.000Z。常规最早界与登记跨多日，OAI 日期不能替换实发日；只恢复精确 New 行或作者原发布，暂不评分、不支持覆盖。
- 小类范围边界：`00595` 完整摘要为科学工作流的 Redis 状态与自动进程扩缩，不涉及模型执行特有约束（PL 明示 Cross，不重复计 PF）；`00166` 完整摘要的分层/无层对照测试通用 HPC 容器构建缓存，不测模型/权重/DL 构建路径；`00304` 为通用解耦内存的副本容错，未建立模型内存身份或恢复接口；`00181` 为硬件 ISA/RTL 的通用机密性验证，不当作模型部署端的保证。保留代码语义和训练数据小样本的相关项，不按组件名忽略局部机制。

## 12-16 确版证据与具名停止点

- 上述 10 项已沿精确版本补完作者侧证据，所有实际对照及可采用上限见[本日 §4](../../05/README.md#4-证据与知识整合)。PDF 使用原件，不把 HTML 未生成当成正文缺件。VideoGen 官网 HTML／网页 PDF 读取工具未返回正文；直接从 [arXiv v1 PDF](https://arxiv.org/pdf/2309.00398v1) 取得 50,431,543 bytes，SHA-256 `9472c2318e37930714cc93fd695a675fb4cd8153d8949ac825b5b01ff39b8a87`，首页确认为 `2309.00398v1`。核 PDF pp.4–8 的 Figure 3、Tables 1–3 及分项消融，特别保留 FVD 反退和 16×256×256 的量化边界。其他后批使用正文所链 v1 HTML/PDF；防御只记录正常请求误拒、效用、测量分母及不能把局部结果当保证，不留样例或操作。
- [2305.07795v2 原页](https://arxiv.org/abs/2305.07795v2)复看仍明示撤回；维持排除，不追读旧版本，不把撤回变为候选，不替代非作者对排除的确认。
- `00254` 的 [OpenReview v1 API 定点请求](https://api.openreview.net/notes?id=d3LYgvc5da) HTTP 403，[v2 API](https://api2.openreview.net/notes?id=d3LYgvc5da)未返回可用记录；workshop 主站现导向后续届。检索到的后来论文引用只支持 workshop 身份，不支持 2023 公开时刻。停在 `d3LYgvc5da` 对应的公开索引、带日期首发条目或 OpenReview 可验证的公开时间字段；本轮不读攻击构造。
- `2309.00008v1` 的精确 ID／标题定向检索未恢复首发原件，结果只复现提交日期。要重开只需该 ID 的目标批 New 行或等价作者第一方带日期正文，不能重复用登记上界补下界。Point-Bind 保留此前同核心早稿与公网可见日分离的停止点；C-PMI、分布式训练通信综述仍需精确版本的历史公告，根 DOI 和当前 OAI 都不是替代。不重复跑原已失败的大分页，也不恢复暂停来源。

## 具名边界的续核

- **Point-Bind 公共事件。** 对原仓两份已知 PDF 提交的 UTC 小时，读 [GH Archive 2023-09-01-4](https://data.gharchive.org/2023-09-01-4.json.gz) 和 [2023-09-02-16](https://data.gharchive.org/2023-09-02-16.json.gz)，流式解压至结束，按原完整仓库名不区分大小写筛选，均没有匹配的公开事件行。该否定只覆盖两个小时、该仓库名；提交后可能在另一时段才推送或仓库才转公开。本次既不把提交算公开，也不由局部归零断言窗前不能读到。只在获得绑定 `e9e7320`、`84ba03b` 或同核心正文的公共推送、回放或带日作者原件时重开，不用继续逐小时扩扫。
- **`2309.00008v1` 的同题原件。** 找到 [ICLR 2024 OpenReview 匿名 PDF](https://openreview.net/pdf?id=dh0RmiwkWY)，主张同为利用通用公开数据改善私有图像生成，但此稿页眉只表投稿场合，没有能确认 09-04 首发的时间字段。不给该条新增候选，也不把另稿存在当作提前公开；继续只等精确 New 行或带日作者正文。
- **小分类题摘分流。** [dispel4py v1（00595）](https://arxiv.org/abs/2309.00595v1) 的实际增量在科学工作流的 Redis 状态分组及伸缩，实验未给模型计算资源、聚合或服务边界；[Charliecloud v1（00166）](https://arxiv.org/abs/2309.00166v1) 比通用容器构建缓存的文件布局与复用，未给模型资产或运行语义的改变；不以 Cross、HPC 或容器关键词准入。[SE 硬件验证 v1（00181）](https://arxiv.org/abs/2309.00181v1) 题摘只支持特定 ISA/RTL 的防御验证，不提供模型服务或加速器的可转移验收，记重要安全排除供非作者核查，不读缺陷构造或复现。三项不改变已保存的实际日榜边界，不代表各栏目全量排除。

## 两条修订的确版与归期

2026-12-16 +08:00 定点回读。目标公告窗仍为北京 2023-09-04；只查这两个 ID，不把同日 OAI 结果扩成逐项任务。

- **同期原件。** Wayback CDX 仅查 08-31～09-10：两篇根摘要、v2 摘要和 v2 PDF 的 200 捕获皆未返回匹配；Availability 就目标日返回的最近 v2 摘要捕获分别在 2024-06-14、2024-06-08。两个主分类 `new` 同样无 200 匹配。实读 [cs.DC 09-08 原 HTML](https://web.archive.org/web/20230908130054id_/https://arxiv.org/list/cs.DC/recent) 新确认 09-04 导航 `skip=41`，所存 H3 到 09-06，不含 09-04 条目；`pastweek?skip=41&show=25/50` 无匹配。[cs.CL 09-01](https://web.archive.org/web/20230901120910id_/https://arxiv.org/list/cs.CL/recent) 只有 09-01 前 25/31 条，[09-08](https://web.archive.org/web/20230908125349id_/https://arxiv.org/list/cs.CL/recent) 只有 09-08 前 25/32 条，目标导航 `skip=147&show=25` 无同期页。没有拿截断的列表排除这两个 ID。
- **版本字段线索，不作公告。** 官方 OAI 原记录的 `datestamp` 都是 2023-09-04，两个 v2 的版本日期仍是投稿。DataCite 两个根记录均为 `arxiv.content/findable`、`version=2`；其中资源日期 `dates[dateType=Updated,dateInformation=v2]` 分别为 [2003.06307](https://api.datacite.org/dois/10.48550/arXiv.2003.06307) `2023-09-04T00:19:46Z` 和 [2304.13301](https://api.datacite.org/dois/10.48550/arXiv.2304.13301) `2023-09-04T00:00:45Z`。这两个字段不同于根 DOI 的记录 `updated`（同日 01:19:37Z、01:23:47Z）；两条精确 v2 DOI 查询均为 404，根 DOI `/activities` 均未返回历史事件。[arXiv DOI 说明](https://info.arxiv.org/help/doi.html)明确替换时更新旧 DOI 元数据，[DataCite schema](https://datacite-metadata-schema.readthedocs.io/en/4.5/appendices/appendix-1/dateType/)将资源 Updated 与 Available 分列；[arXiv 自身的反例](https://api.datacite.org/dois/10.48550/arXiv.0704.0047)同一 v1 的 Available 是 2007-04、Updated 是 2009-12。不能把 Updated 直接改名为公告时间，也未取得能证明 2023 年该字段必定在 v2 公开后才生成的对应关系。按[当期批门](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)，综述名义最早为北京 09-04 08:00，Text-to-SQL 名义最早已是 09-01 08:00；两条 09-04 Updated 都是具名线索，不据此签本窗 Replacement。
- **2003.06307：确认有实质证据增量，日期外部保留。** [v1](https://arxiv.org/pdf/2003.06307v1) §§II–VIII 已有同步／拓扑／压缩／通信与计算调度的分类、已有工作证据和理论收敛对比；[v2](https://arxiv.org/pdf/2003.06307v2) §1.3 与 §§3.5、4.4、6.5 新增 FedML/MPI 统一设定下的实测：CIFAR-10/ResNet-20 与 Shakespeare/字符级 LSTM、4～32 个 RTX 2080 Ti worker、PyTorch 1.7。Table 2 中 32 worker、ResNet-20、学习率 0.1 时，BSP/ASP 测试准确率为 89.21%/0.00%，不是无条件等质；Table 8 中 4 worker、同任务与学习率，BSP 无压缩、Top-k、EF-Top-k（后二者压缩率 1000）分别为 91.25%/62.66%/90.88%。这些表比较准确率，不量出同目标质量的墙钟、实际线量、压缩编解码、同步/重叠与长尾全账，不外推 LLM 集群。已完成必要版差判断，但不入本窗、不评分、不供 Books。重开只收能绑定该 v2 的同期 Replacement 行、官方邮件/公告导出，或能证明此版正文已公开的等价证据；不重读根稿。
- **2304.13301：中心机制非新增，证据界限收口。** [v1 §§3.1–3.3、Algorithm 1](https://arxiv.org/pdf/2304.13301v1#page=6) 已有去语义化骨架 k-NN、按问题与 schema 相关性缩小表列、生成/执行失败后用全 schema 回退一次。[v2 §§3.1–3.2、4.1、Tables 1–2](https://arxiv.org/pdf/2304.13301v2#page=6) 的公式有小改：v1 Eq. (4) 把名称与取值匹配直接加到语义距离项，v2 Eqs. (3)–(4) 对这两种匹配之和加权，§4.1 给 `beta=0.5`；没有单独隔离该权重的对照。另明确 cosine、`k=8` 与 text-davinci-003，把前版 Table 2 的检索对照与 Fig. 2 的过滤/回退消融整理成表；§3.2.3 将失败重试描述为有上限，但未给具体上限或按重试预算配平的新对照。Spider 主行 VA/EX/TS 两版均 99.0/87.8/84.8。Spider-DK 的 TS 在 v1 Table 1 是 69.7；v2 Table 1 留空且脚注称不适用，但同版 Table 2 仍报 69.7。将其保留为报告口径冲突，不拿来跨版比较，也不把执行成功当语义正确。现有证据不支持按重要机制修订再收；[Springer 章节](https://link.springer.com/chapter/10.1007/978-981-99-7022-3_23)的 First Online 11-10 是另一个出版事件。本次不为这个排除追更多日期；只有同期确版原件连同实质更正或新实验能改变处置时才重开。
