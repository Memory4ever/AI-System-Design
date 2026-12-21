# 2023-10-13 Daily：来源与首批校准材料

对应[日报](../../13/README.md)。只处理北京时间 2023-10-12（UTC `[2023-10-11T16:00Z, 2023-10-12T16:00Z)`）。启动时该日没有 README 或同日来源。未访问暂停的混元、Weekly 入口或 Catchup。

## 公告日期与实际检索

- [同期 arXiv 日程与发号规则](https://github.com/arXiv/arxiv-docs/blob/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：纽约 10-10 14:00 EDT 截止之后、10-11 14:00 EDT 截止之前的 v1，最早公告时隙为 10-11 20:00 EDT，即 10-12 00:00Z / 北京 08:00。日程不是实际发布；用精确 v1 提交史和同 DOI 的 `arxiv.content/findable` 登记上界闭合日期。未把提交、DOI 登记或抓取时间当公开秒或全球首发。
- [DataCite 公开登记窗口](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.%2A%20AND%20registered%3A%5B2023-10-11T16%3A00%3A00Z%20TO%202023-10-12T15%3A59%3A59Z%5D&page%5Bsize%5D=1000) 返回 877 个 DOI，`data` 877、无下一页。subject 过滤 `cs.CL/LG/AI/DC/CV/RO/AR/PL/OS/PF/IR/MA`（任一命中，一 DOI 一次）为 334 个登记条目，不是 334 篇项目候选。以模型设计与训练、GPU/带宽/推理状态、跨模态输入及生成、Agent/RAG/评价为主题取线索；包含常用同义词（expert/routing、cache/memory、embedding/retrieval、instruction/judge 等），同时浏览边界题名。登记页不恢复 Cross/Replace，也不保证每个条目在预期批次。
- 对聚合 `/list/cs/new` 与 `cs.CL/LG/AI/DC/CV/recent` 查 Wayback exact CDX 10-11～14 日，另查 `/list/cs/new*`、`cs.CL/pastweek*` 与 `export.arxiv.org/list/cs/new`。[聚合最近回放](https://web.archive.org/web/20231013210227id_/https://arxiv.org/list/cs/new)实际三个栏目都标 Fri 13 Oct 23；[CL](https://web.archive.org/web/20231014144323id_/https://arxiv.org/list/cs.CL/recent)、[LG](https://web.archive.org/web/20231014145616id_/https://arxiv.org/list/cs.LG/recent)、[CV](https://web.archive.org/web/20231014144617id_/https://arxiv.org/list/cs.CV/recent)均只展示 Fri 13 Oct 首屏前 25，不能代本窗。未取到 10-12 精确公告原榜，不写任何当日 New/Cross/Replace 总数；定点可用的 v1 照常归属。

## 首批日期与贡献判断

读取下列 v1 原文完整题摘及 Submission History；登记行与原件身份一致，`client=arxiv.content`、`state=findable`；除单列例外，UTC 提交为 10-11，登记皆为 10-12。结合上文最早界，表中 arXiv 事件均落北京时间 10-12。此表是作者供独立校准的材料，不是校准回执。

| v1 原件 | 提交 → 登记（UTC，后者链接为精确 DOI） | 待独立核的准入点 |
| --- | --- | --- |
| [CacheGen](https://arxiv.org/abs/2310.07240v1) | 07:08:20 → [01:30:11](https://api.datacite.org/dois/10.48550/arxiv.2310.07240) | 复用远端 KV 不能只省 prefill；必须让网络负载、恢复计算与质量同时过关。逐 chunk 的压缩级别或原文回退是另一项执行选择，不是仅做存盘。 |
| [MatFormer](https://arxiv.org/abs/2310.07707v1) | 17:57:14 → [01:41:11](https://api.datacite.org/dois/10.48550/arxiv.2310.07707) | 共同优化嵌套 FFN 子网，层可异宽导出，改变每档独训与事后裁掉的选择。参数共享不代工作点。 |
| [InstructRetro](https://arxiv.org/abs/2310.07713v1) | 17:59:05 → [01:41:20](https://api.datacite.org/dois/10.48550/arxiv.2310.07713) | 把 retrieval-augmented continued pretraining 与部署检索分开问；编码器消融不是答案公开事实或无需外部证据。 |
| [Found in the Middle](https://arxiv.org/abs/2310.07712v1) | 17:59:02 → [01:41:19](https://api.datacite.org/dois/10.48550/arxiv.2310.07712) | 排序不能只把单一输入次序当固定测量；固定候选集、改变输入排列、聚合输出，同时计多调用费和反例。 |
| [LLMBar](https://arxiv.org/abs/2310.07641v1) | 16:38:11 → [01:39:39](https://api.datacite.org/dois/10.48550/arxiv.2310.07641) | 将指令符合性与更讨喜的回答分离，以自然配对和定向反例分报裁判准确度；不拿总分签发通用裁判。 |
| [QFT](https://arxiv.org/abs/2310.07147v1) | 02:47:40 → [01:27:58](https://api.datacite.org/dois/10.48550/arxiv.2310.07147) | 将全参数仍可更新与状态存储位宽拆开，比较低位梯度、动量及实际峰值。 |
| [SUT](https://arxiv.org/abs/2310.07096v1) | 00:38:57 → [01:26:46](https://api.datacite.org/dois/10.48550/arxiv.2310.07096) | 共享参数、实际执行深度和稀疏专家并非同一个成本旋钮。 |
| [Adaptive Gating](https://arxiv.org/abs/2310.07188v1) | 04:30:18 → [01:28:57](https://api.datacite.org/dois/10.48550/arxiv.2310.07188) | 逐 token 改 top-k 后，实测层时间不随 nominal FLOPs 同比下降。 |
| [DTR](https://arxiv.org/abs/2310.07138v1) | 02:23:18 → [01:27:45](https://api.datacite.org/dois/10.48550/arxiv.2310.07138) | 相邻时间步重叠路径优于随机 mask，不能以结构 mask 认证 kernel 节省。 |
| [VeCLIP](https://arxiv.org/abs/2310.07699v1) | 17:49:13 → [01:41:00](https://api.datacite.org/dois/10.48550/arxiv.2310.07699) | caption 强化带来任务间逆向变化，保留混合和原描述对照。 |
| [ScaleCrafter](https://arxiv.org/abs/2310.07702v1) | 17:52:39 → [01:41:04](https://api.datacite.org/dois/10.48550/arxiv.2310.07702) | 推理期空间感受野和超训练画幅的生成结构相关。不把无训练等同于无额外运行费用。 |
| [Sparse Fine-tuning](https://arxiv.org/abs/2310.06927v1) | **10-10** 18:28:38 → [01:22:48](https://api.datacite.org/dois/10.48550/arxiv.2310.06927) | 学出的稀疏度、质量回收与可执行稀疏格式分验。提交已经过上一个批次截止，仍用上文公告时隙。 |
| [Embedding Decomposition](https://arxiv.org/abs/2310.06977v1) | **10-10** 19:56:10 → [01:23:59](https://api.datacite.org/dois/10.48550/arxiv.2310.06977) | 翻译 decoder 几何指标的 corpus 与单句结论不互证。 |
| [HtT](https://arxiv.org/abs/2310.07064v1) | **10-10** 23:07:01 → [01:26:02](https://api.datacite.org/dois/10.48550/arxiv.2310.07064) | 离线归纳检查的规则与测试问答分开，保留失败 hop。 |
| [Diversity of Thought](https://arxiv.org/abs/2310.07088v1) | 00:01:41 → [01:26:35](https://api.datacite.org/dois/10.48550/arxiv.2310.07088) | 在线多采样和提示多样性是不同预算。 |
| [LLark](https://arxiv.org/abs/2310.07160v1) | 03:12:47 → [01:28:17](https://api.datacite.org/dois/10.48550/arxiv.2310.07160) | 复用音乐表征条件，保 key 与 genre 两类相反证据。 |
| [CoPAL](https://arxiv.org/abs/2310.07263v1) | 07:39:42 → [01:30:43](https://api.datacite.org/dois/10.48550/arxiv.2310.07263) | 执行层失败和高层目标差异需要不同的反馈。 |
| [CONNER](https://arxiv.org/abs/2310.07289v1) | 08:22:37 → [01:31:23](https://api.datacite.org/dois/10.48550/arxiv.2310.07289) | 事实性与任务帮助不能互作代理。 |
| [Parrot](https://arxiv.org/abs/2310.07301v1) | 08:36:43 → [01:31:40](https://api.datacite.org/dois/10.48550/arxiv.2310.07301) | 可学习的用户侧数据生产与真实人群仍有差。 |
| [Fast-ELECTRA](https://arxiv.org/abs/2310.07347v1) | 09:55:46 → [01:32:45](https://api.datacite.org/dois/10.48550/arxiv.2310.07347) | 原替换生成器改为固定 LM 并分开课程，保 uniform 反证。 |
| [Visual RL Plasticity](https://arxiv.org/abs/2310.07418v1) | 12:05:34 → [01:34:27](https://api.datacite.org/dois/10.48550/arxiv.2310.07418) | 同交互预算下学习阶段和 critic 可塑性影响 replay。 |
| [LLM Embedder](https://arxiv.org/abs/2310.07554v1) | 14:59:53 → [01:37:38](https://api.datacite.org/dois/10.48550/arxiv.2310.07554) | 共享模型必须分任务核对其训练与检索消费者。 |
| [Goodtriever](https://arxiv.org/abs/2310.07589v1) | 15:30:35 → [01:38:27](https://api.datacite.org/dois/10.48550/arxiv.2310.07589) | 仅防御效果、评价代理和公开延迟，不采攻防绕过。 |
| [Heterogeneous Attention ViT](https://arxiv.org/abs/2310.07664v1) | 17:09:19 → [01:40:10](https://api.datacite.org/dois/10.48550/arxiv.2310.07664) | 前层注意力静态化和后层 token 合并需分机制与实测。 |
| [NEWTON](https://arxiv.org/abs/2310.07018v1) | **10-10** 21:08:51 → [01:24:55](https://api.datacite.org/dois/10.48550/arxiv.2310.07018) | 场景回答准确度与属性一致性必须分别验，不能代物理行动。 |
| [Uni-paint](https://arxiv.org/abs/2310.07222v1) | 06:11:42 → [01:29:45](https://api.datacite.org/dois/10.48550/arxiv.2310.07222) | 修补边界与跨模态条件冲突都可能失效。 |
| [Chinese Instruction Tuning](https://arxiv.org/abs/2310.07328v1) | 09:18:09 → [01:32:19](https://api.datacite.org/dois/10.48550/arxiv.2310.07328) | 同族方法扩 adapter 不保证同一评价表单调上涨。 |
| [Hierarchical Memory for Data Condensation](https://arxiv.org/abs/2310.07506v1) | 14:02:11 → [01:36:30](https://api.datacite.org/dois/10.48550/arxiv.2310.07506) | 存储共享基元与生成用样本要分开控制。 |
| [Linear Latent World Models](https://arxiv.org/abs/2310.07582v1) | 15:20:07 → [01:38:17](https://api.datacite.org/dois/10.48550/arxiv.2310.07582) | [早前 Nanda 等](https://arxiv.org/abs/2309.00941v1)已给线性棋盘与干预，此处只取确版 §4.2 层×阶段反侧；v2 的提交已是 10-12 18:14:40Z，不混用。 |
| [Ultima](https://arxiv.org/abs/2310.06993v1) | **10-10** 20:25:56 → [01:24:21](https://api.datacite.org/dois/10.48550/arxiv.2310.06993) | 分类切片补命中。DOI 当前元数据题为 OptiReduce，官方 v1 摘要和固定 PDF 明确叫 Ultima；仅取 v1 归约和误差对照，后版不是本窗。 |
| [FedMFS](https://arxiv.org/abs/2310.07048v1) | **10-10** 22:23:27 → [01:25:38](https://api.datacite.org/dois/10.48550/arxiv.2310.07048) | 分类切片补命中。同累计上传字节下对照贡献/成本，模态缺失与主动选择不传分开，不作隐私证据。 |

[OpenReview 官方公开时钟定义](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public)：从公共 title search 精确匹配 MatFormer [89XNDtqhpL](https://openreview.net/forum?id=89XNDtqhpL)、InstructRetro [4stB7DFLp6](https://openreview.net/forum?id=4stB7DFLp6)、LLMBar [tr0KidwPLc](https://openreview.net/forum?id=tr0KidwPLc)，三项早期会议 note 的 `odate=1697213872796`，北京 10-14，不是本窗窗前渠道；其另一些会议 note 更晚。CacheGen 与 Found in the Middle 的同名索引副本无 `odate`，不能补早发或替代原文。

代表性排除供校准：本窗附近 Meta 卡上的 SLAP 和 Spurious Features 是既有论文的转录线索；[四月 SLAP v1](https://arxiv.org/abs/2304.11235v1)已有 3D token 与该组成功率，[六月 Spurious Features v1](https://arxiv.org/abs/2306.12673v1)已有 Waterbirds、线性分解和最差组评价，卡未给新版本差异。安全敏感标题仅做范围区分，不追操作。只据日期或词面不能排除稳健的负结果或跨学科主线。

其余题摘抽查与代表性排除：领域应用不作主线；例如 2310.06929 是特定天体模拟重建，2310.07131 是医学影像生成，不追生物/医学应用实现。2310.06936/06987/07219/07298/07632/07676/07710 只处置安全敏感主题边界，未核可操作的攻防、规避或水印技术。在范围但未选：[Self-refined Open-Source Models](https://arxiv.org/html/2310.07611v1)的 Tables 3–4 和附录以对 ChatGPT 的相似度及 PeRFICS 组合预算评价，未隔离真实任务正确性、同生成配置与价格，不从重新排名提炼通用选择策略；[Closed-book QA](https://arxiv.org/abs/2310.07008v1)的候选类型注入主要限现有 KG QA 任务，不能直接替开放检索验证；[Cognitive Agents](https://arxiv.org/abs/2310.06846v1)的题旨是把 LM 当知识途径，未见足以建立新 Agent 事实状态接口的对照，且 v1 提交与登记相隔一月不补充定日。LLark 的 [Spotify 作者页](https://research.atspotify.com/2023/10/llark-a-multimodal-foundation-model-for-music)仅校身份，不增加第二个家族。

## 旧稿查漏与实际重开点

[arXiv 官方 OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2023-10-12&until=2023-10-12&metadataPrefix=arXivRaw&set=cs)，`arXivRaw`、`set=cs`，XML 解析 366 记录、无 resumption token；只把 datestamp 与相邻版提交日期作为查漏，不认证历史更换公告。多次再更新的稿件未必仍保留 10-12 datestamp，故不能替代 10-12 原始公告。只比较与项目有关的相邻版，不将 OAI 结果含的旧 ID、跨类或 v1 都算重要修订。

- [Compresso v1](https://arxiv.org/html/2310.05015v1)→[v2](https://arxiv.org/html/2310.05015v2)、[Explaining Neurons v1](https://arxiv.org/html/2310.06200v1)→[v2](https://arxiv.org/html/2310.06200v2)、[Constructive Alignment v1](https://arxiv.org/html/2310.06450v1)→[v2](https://arxiv.org/html/2310.06450v2)、[SIDDM v2](https://arxiv.org/html/2306.12511v2)→[v3](https://arxiv.org/html/2306.12511v3)、[Multi-timestep Models v1](https://arxiv.org/html/2310.05672v1)→[v2](https://arxiv.org/html/2310.05672v2) 的段落、标题、表行和图注规范化后各对完全吻合；这是明确可复查的文本切片排除，不声称原 PDF 或像素相同。只在见到改变结论的实现、图像或勘误信号时重开。
- [UniChart v2](https://arxiv.org/html/2305.14761v2)→[v3](https://arxiv.org/html/2305.14761v3) 同样对读，规范化文字/表行只新增致谢，不重计图表理解机制。[DiM v1](https://arxiv.org/html/2303.04707v1)→[v2](https://arxiv.org/html/2303.04707v2) 主机制均有 GAN 发生器、logit 匹配、models pool 和跨架构实验；新版替换部分表格基线，不将旧机制视为差额。若得到更改直接影响采用的固定榜/更正说明，定点核 Table 2 而非重收论文。
- [FActScore v1](https://arxiv.org/html/2305.14251v1)→[v2](https://arxiv.org/html/2305.14251v2)：原子事实计分、条件化于有回应的分母，以及抽样与覆盖问题均在 v1。v2 附录 A.5 新公开呈现了英文 Wikipedia 作知识源的覆盖质疑与作者检查，另有同证据库下的附录/结果整理。可用的历史修订时钟仍缺，不入 §3；如有同版带日公告，只重开 Wikipedia 覆盖检查及对应表/分母，不重复旧分数。
- [VerifAI v1](https://arxiv.org/html/2307.02796v1)→[v2](https://arxiv.org/html/2307.02796v2)：v1 已分检索、重排和核验；v2 §4 新明确支持/矛盾/未知的报告协议与文字、表格实验设置。只允许同条件原文的确版差额，不把用户/模型给的判断当事实；没有本窗确切公开 witness，不入候选。
- [GPT-4V qualitative v1](https://arxiv.org/html/2309.17421v1)→[v2](https://arxiv.org/html/2309.17421v2)：比较指点输入、多图、反事实与限制，两版文字有整理，原列的定性示范不能算新增受控评估，不采安全敏感实例。只在图号对应有新增受控结论时重开。[LLM scaling v1](https://arxiv.org/pdf/2310.05350v1)和 [v2 固定 PDF](https://arxiv.org/pdf/2310.05350v2)的 Table 1 都给同样的 13B mT5-XXL、2/4/8 节点，固定步数与有效 batch 的各组最快 step；两版已经明确讨论 ZeRO-3 通信及 8 节点慢于 4 节点的反侧，不重收。
- 辅助 [HF 目标日 API](https://huggingface.co/api/daily_papers?date=2023-10-12) 返回三个 pick，只作线索。直接复查 [Prometheus DOI](https://api.datacite.org/dois/10.48550/arxiv.2310.08491)、[EIPE-text DOI](https://api.datacite.org/dois/10.48550/arxiv.2310.08185)、[LangNav DOI](https://api.datacite.org/dois/10.48550/arxiv.2310.07889) 的唯一 v1 提交为 10-12 16:50:08Z、10-12 10:21:37Z、10-11 20:52:30Z，均过前一批截止，登记分别为 10-13 01:33:32Z、01:26:21Z、01:19:24Z；同样联立限定北京 10-13，不用 HF 时间字段搬日。

## 补查原榜和两项具名修订

- [Wayback CDX](https://web.archive.org/cdx/search/cdx)补测 2023-10-11～13、仅 200，具体为 `arxiv.org/list/cs/recent`、`arxiv.org/list/cs/pastweek*`、`arxiv.org/list/cs.{CL,LG,AI,CV}/new*`、`{export.arxiv.org,rss.arxiv.org}/rss/{cs,cs.CL}` 共十个查询，均返回 JSON 空列表。[Common Crawl 公开索引批次](https://index.commoncrawl.org/collinfo.json)的相邻抓取区间在 10-05 截止和 11-28 起始，不能覆盖 10-12。另核公开月档 `zhuwenxing/daily_arxiv:archives/2023/10.md`，只有题名/论文号/代码，不含日报公告或确版；`zhuhu00/Paper-digest:Arxiv_Daily_Notice` 的 10-12、10-13 两个约定日文件均返回 404。上述都不是公告零记录。只等带 10-12 标题与必要栏目/版本的同期公告原件或官方订阅原信；不重查已取到的次日首页或已日期闭合的 v1。
- **FActScore。** 具体新增只认 [v2 Appendix A.5](https://arxiv.org/html/2305.14251v2#A1.SS5)：从被英文 Wikipedia 判未支持且人物稀有/很稀有的 ChatGPT 输出抽 30 条，扩到网页核对，3 条获支持。不是全球幻觉率或英文 Wikipedia 全体漏报率；[v1 §3 和 A.5](https://arxiv.org/html/2305.14251v1#A1.SS5)已有事实粒度、分歧与按是否回应分母，不重收。按 arXiv 相邻版，唯一 v2 提交为 10-11 05:27:50Z；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2305.14251)的 v2 `Updated=10-12T00:12:46Z` 与 OAI 同日仍非发布见证。Wayback exact CDX 10-10～13 对无版本摘要、v2 摘要、v2 PDF 均为 `[]`；[官方仓 main 窗口](https://github.com/shmsw25/FActScore/commits/main/?since=2023-10-11T16%3A00%3A00Z&until=2023-10-12T15%3A59%3A59Z)为空，[PyPI](https://pypi.org/pypi/factscore/json)的 0.2.0 首次上传 10-14 22:28:15Z 已窗外，且不是论文。具名 [OpenReview](https://openreview.net/forum?id=GLA4ablO3M) 公开 note 与 ACL 后刊在窗后。只等能绑定 v2 A.5 抽样差额的当日公告/正文，不入候选或 Books。
- **VerifAI。** [v2 §4](https://arxiv.org/html/2307.02796v2#S4) 明写证据不足出 `not related`，但为了与仅输出 true/false 的 PASTA 比较，某些不足证据行将 PASTA 的 false 计对；这两层判定不能写成同一观测。0.88 等原对照及检索层分工已在 v1，不当 v2 突破。v2 提交 10-11 03:16:23Z，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2307.02796)的 `Updated=10-12T00:11:02Z` 不是公告；同三条 exact CDX 查询均无回放，[CIDR 2024 定稿](https://www.cidrdb.org/cidr2024/papers/p5-tang.pdf)不能给 v2 时钟。只在取得含该计分规则且能绑定目标日的 v2 正文/公告后重开，不拿 OAI 与同年不同题的 note 冒充证据。
- 系统分类补筛的代表排除：取完整题摘后，[Intel AMX/Horovod](https://arxiv.org/abs/2310.06916v1)是特定图像迁移案例，未给可迁移的新并行语义；[Open SYCL](https://arxiv.org/abs/2310.06947v1)对 CUDA/HIP 的跨设备成本评价限所测科学算子，不作为 LLM kernel 的泛化证据。对 Ultima 与 FedMFS 保留可改变设计判断的确版对照。

## Books 写前交接

下列是作者提出的唯一落点和可独立核验的差额，不是 PRE 回执或写入授权。各章和相邻段仅只读。

- **MatFormer，`MODEL-FFN` Ch16。** 候选位置：[共享调用与深度分配](../../../../../books/part-02-model/16-feed-forward-mlp.md#共享调用与深度分配)的切片/重复调用对照之后、固定总宽度的层间重新分配之前。现有两侧分别处理切片、执行调用次数、事先给定总宽度，不说明怎样共同训练几档独立可导出的模型。[v1 §§3.2–3.3、Fig. 2、Appendix B/Table 4](https://arxiv.org/html/2310.07707v1#S3.SS2)给出固定档位各自前向/加权损失、共享反向计算，再按层选不同宽度；导出的混搭档未逐个监督。拟建议只写共同训练、按计算预算导出、实际质量/墙钟独立验；保 2.326 s/step 对单 XL 0.728 s 及与四档分别训练不同总账，不能把宽度切片解释成任意子网免费或 KV 等价。不在 Ch48 再写。
- **InstructRetro，`TRAIN-PRETRAINING` Ch28。** 候选位置：[Context 与参数知识段](../../../../../books/part-04-training-system/28-pretraining.md#更多-context-可能降低知识写入参数的压力)，在外部证据被普通 token 消费的近邻之后、切换到匿名化语料支线之前。现有段落明确要分辨参数写入和当前上下文读用，尚未把“训练期专用 encoder 与部署期 prompt 证据是两个消费者”放入同一消融。[v1 §§3.2、5.1、5.3/Tables 3–4](https://arxiv.org/html/2310.07713v1#S5.SS3)在相同新增 100B 主训练 token 下给 GPT-fitting 对照；Retro encoder 参加预训，不参加实际 SFT，推断开/关的相邻组保 NQ EM 38.6/38.9 和 doc2dial F1 35.95/35.74，NQ/TriviaQA 仍在 prompt 放 DPR 片段。拟只写训练/评估各读哪条证据路径；不写普遍“去掉检索也行”、不声称网络增益单独造成、不在 Ch76 重复。整套继续训练、离线库和在线检索费用保留。
- **Ultima，`TRAIN-DISTRIBUTED-TRAINING` Ch36。** 候选位置：[退化链路小节](../../../../../books/part-04-training-system/36-distributed-training.md#退化链路仍在线时collective-需要-bandwidth-state-schedule)中 OptCC 的完整归约反侧之后、Nezha 的双路径分片之前。当前会改变数据流但不减少有效贡献；前文编码聚合的完整可解与部分参与也不能替代这里的“仍有慢 rank、截止时缺部分梯度”。[v1 §§3、5.1–5.3/Table 3/Fig. 15](https://arxiv.org/pdf/2310.06993v1)支持成对比较完整等候、会缺失部分梯度的有界等待、用于分散误差的额外成本；局部 Table 3 不代训练至同目标及各 rank 一致性验收。若需要严格完整更新、缺失偏置/收敛失稳或无同预算比较，则保可靠收齐、拓扑重排或缩容恢复；不写成通用 AllReduce 等价替换。无配置复现、无 Books 授权。
