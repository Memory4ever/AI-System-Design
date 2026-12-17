# 2023-09-20 Daily：来源与作者侧交接

2026-12-16T11:01:33+08:00；本窗为 2023-09-19 北京时间。没有更改 Books、状态或索引。

UTC 来源窗 [09-18T16:00Z, 09-19T16:00Z)。依日期重载合同、只按本窗处理。

## 查询和公告时钟

- 官方 Atom：`submittedDate:[202309151800 TO 202309181800]`；cat 为 cs.CL/LG/AI/DC/CV/AR/PL/IR/RO；title 上用 transformer、diffusion、inference、retrieval、multimodal、agent、training，all 上用 "language model"。从 0 请求 150，实取 134/134。只是名义提交切片；本日不逐篇追模板外的宽类。
- Wayback Availability 对 09-18 12Z 的 cs/new 近邻仍是 09-16 12:09:22Z，已知原页三栏是 Fri 15 Sep，不作 Tue 19 Sep 负证。目标三栏需要官方同期标题/原行。
- 下表逐条取得 DataCite JSON：client `arxiv.content`，publisher arXiv，state findable。全部最早界 09-19T00:00Z；用 [日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)及原始 v1 提交，registered 为最晚界，均为 BJT 09-19；不替代全球首公开或修订时钟。

| ID 和登记原件 | v1 提交 UTC | registered UTC |
| --- | --- | --- |
| [08708](https://api.datacite.org/dois/10.48550/arXiv.2309.08708) | 09-15 19:00:00Z | 09-19 01:54:47.000Z |
| [08963](https://api.datacite.org/dois/10.48550/arXiv.2309.08963) | 09-16 11:31:58Z | 09-19 02:00:30.000Z |
| [08968](https://api.datacite.org/dois/10.48550/arXiv.2309.08968) | 09-16 11:58:34Z | 09-19 02:00:36.000Z |
| [09117](https://api.datacite.org/dois/10.48550/arXiv.2309.09117) | 09-17 00:29:32Z | 09-19 02:03:55.000Z |
| [09298](https://api.datacite.org/dois/10.48550/arXiv.2309.09298) | 09-17 15:19:29Z | 09-19 02:07:56.000Z |
| [09400](https://api.datacite.org/dois/10.48550/arXiv.2309.09400) | 09-17 23:49:10Z | 09-19 02:10:10.000Z |
| [09507](https://api.datacite.org/dois/10.48550/arXiv.2309.09507) | 09-18 06:38:24Z | 09-19 02:12:35.000Z |
| [09530](https://api.datacite.org/dois/10.48550/arXiv.2309.09530) | 09-18 07:17:52Z | 09-19 02:13:06.000Z |
| [09958](https://api.datacite.org/dois/10.48550/arXiv.2309.09958) | 09-18 17:30:46Z | 09-19 02:23:02.000Z |

## 具名排除与日源

- Meta 目录两项： [EgoTV](https://ai.meta.com/research/publications/egotv-egocentric-task-verification-from-natural-language-task-descriptions/) 与 [03 月原稿](https://arxiv.org/abs/2303.16975v1)共享题名和主要方法，刊目没有单列新的评测证据，不能重报；另一项 General In-Hand Object Rotation 局限专用控制。在深读候选中仅采用安全机制及正常服务边界。
- OpenAI RSS 当窗为 [Red Teaming Network](https://openai.com/index/red-teaming-network/)，只记外部评估者与网络招募，未提供防御有效性证据。Anthropic 新闻存档结构化 publishedOn：RSP `2023-09-19T07:00:00-07:00`；Trust `2023-09-19T05:00:00-07:00`。BCG 的历史时间字段为 09-14，不作为当窗正项。政策原 PDF 绑定首版生效日，不引用后版细节。
- Google DeepMind 刊目本日 AlphaMissense 列项只按主线范围排除，不研究方法、参数、操作或生物应用。Google Research 09 月博客在 15→21 之间无条目。
- [剪枝性能预测 v1](https://arxiv.org/html/2309.09507v1)已定日，§3.2–3.3 以 525 个架构真实测分拟合，在 10,000 个采样里按预测择 18 个再实评；后段还扩大某些层裁剪比例，超出样本域。比较未把建训练集、挑模型和复评成本纳入等预算搜索基线，已核对照不足以改变现有“代理先筛、真实任务复评”判断，不取论文的最优或性能叙述。纯法律分类、遥感、医疗领域直接应用不据主题词进表。
- [Struc-Bench v1](https://arxiv.org/html/2309.08963v1) 和 [OWL v1](https://arxiv.org/html/2309.09298v1)精确身份已核；`arxiv.content/findable`、最早界 09-19 00:00Z 与上表最晚界同在北京时间 09-19。Struc-Bench v2 另有 09-19 05:58:47Z 提交，不用提交字段把它当同批重要修订；当前报告只取 v1 的结构与内容分帐。OWL 只读适配器与受测范围，不提取安全领域操作内容。
- [日报 §5](../../20/README.md#5-缺口与下一步)为复核入口。上表 DOI 与独立校准是不同层。

## 续跑证据与校准边界

- UTC 日切片统一用 `2023-09-18T16:00Z` 到 `2023-09-19T16:00Z`，再过滤实际日期。Qwen main 显示 2 项 `fb3180d`、`b86a0f2`，Qwen-VL master 显示 `e7045b8`，三条 committedDate 都是北京 09-18、无续页。HF API 对 Qwen-7B、Qwen-7B-Chat、Qwen-VL、Qwen-VL-Chat 分别返回 30、36、33、50 条，窗内命中均无；前两仓最早可见提交为 09-24，后两仓最早为 08-18/22 UTC。ModelScope 四仓 revisions 成功返回 RevisionMap，只用作分支/标签辅助，不替旧提交历史。
- Moonshot 旧官网 master、ChatGLM2 main、ERNIE release/v1.5 的同窗 GitHub 切片均为有效空且无续页。Seed 2023 EU/EN 入口以 `x-tt-locale: US` 取 11/11，无续；`ArticleMeta.PublishDate` 的邻点为 09-09 与 10-20，勿用 UpdateTime 判断发布。本轮 CDX 限 `from=20230919&to=20230920&filter=statuscode:200`：DeepSeek 官网、Kimi 入口、智谱 Research、Seed Research、文心 Blog、MiniMax 英文 Blog、Google Research Publications 的精确路径均返回空。空快照只说明该查询没恢复历史，不抵消机构缺口。
- [Bard 原发布](https://blog.google/products/bard/google-bard-new-features-update-sept-2023/) 的 `article:published_time` 字段只标 `2023-09-19`，按官方日期精度入窗。Workspace 扩展和 Search 双查是产品功能说明；没有作者公开的协调机制、实测可靠性或防御执行证据，不另入 §3。
- CS 总榜与 cs.CL/LG/AI/CV/DC 的 `/list/<cat>/new` 同窗 CDX 返回空；Availability 的 09-19 多个时点仍指向 09-16 捕获。09-20 12Z 的最近项是 09-23 12:42:30Z，回放响应返回的第一个真实栏头是 Fri 22 Sep，不归本窗。保留当时公告原件或具名修订通知作为恢复点，不把 `134` 宽切片升作榜单覆盖。
- 对比解码的 GSM8K β 扫描在 v1 Table 3，MATH/SVAMP 反侧在 Table 4。CulturaX v1 §2.2 只对清洗后大于 100K 文档的语言执行该去重；HF 官方历史提交接口返回 401，当前 card 不能证明哪天向公众开放。

## 验收前补查

- 重新解析官方 Atom 实际 XML，确认 134 个 entry，而非 134 个当日已发布贡献；按原窗口再筛设计反证、训练正则、端侧执行、结构化检索与具名旧发布。下列登记日期实际来自各自 DataCite 原件（`arxiv.content/findable`，当批名义最早界 09-19 00:00Z），所列均指 v1 核读，不把当前元数据列出的 v2+ 当当窗内容。
- **[PDFTriage v1](https://arxiv.org/html/2309.08872v1)**，登记为 01:58:26Z。§3/Table 2 以页、分节和图表 caption 的地址化读取与语义检索并存，caption 工具不是读取图表单元格。§5 的人审比较绑定同一批文档任务，但路由、输入片段及其数量一起变，不能把总体差额单因素归到检索算法。Ch76 已有文档结构与检索、查询、答案核验分账；候选可保历史的显式结构路由分支，Books 不拟重复写基本原则。
- **[nn-JIT.web v1](https://arxiv.org/html/2309.08978v1)**，登记为 02:00:50Z。§§4–5 把 tensor IR 到 Wasm 的翻译与 WebGPU 仍需 target-specific 编译区分；目标参数搜索要单计首轮成本与可摊销的后续费用。§7 的固定设备频率、MatMul 微基准和端到端模型是不同证据；不以受测结果推生产 LLM、GPU 驱动等价或端侧统一提速。Ch49 携带 WebGPU dispatch 与 execution contract；先保为编译和搜索开销的窄候选，不与 2024 v2 重复记同一机制。
- **[LoRA-RLHF v1](https://arxiv.org/html/2309.09055v1)**，登记为 02:02:33Z。§2 共享低秩训练路径与 §3.2/Figs. 2–3 对照的是受测 AlpacaFarm PPO；取消 KL penalty 后真实 KL 更快积累，局部 win rate 仍可保持，不意味着 LoRA 代替参考分布约束。Ch31 是正则与真实 KL 的 owner，Ch30 不重复接管；只保留偏好评审与分布距离不可互代的反例。
- **[跨语言编辑 v1](https://arxiv.org/html/2309.08952v1)**，登记为 02:00:13Z。§4.3 Table 6 给源语言等义答案再评分后仅局部提高，不能把目标语失败全归语言标签；§4.2 的 edit reliability 和近邻保留按不同问题验。后发表 v2 的训练样本剂量及新增模型已有 2024-06-01 独立档，本日不回填。**[Dense Retriever 选型 v1](https://arxiv.org/html/2309.09403v1)**，登记为 02:10:14Z，§§5.2–5.6 候选伪痕迹的 domain 间相关方向不稳定，最佳方法在所报平均差额上仅打平 in-domain 排名基线；可作反例，未据此改工程选型。以上新增具名审阅及处置是作者侧，不在原九项回执中。
- **[ChainForge v1](https://arxiv.org/pdf/2309.09128v1)**，登记为 02:04:10Z；作者 [2023-05-23 公告](https://ianarawjo.medium.com/introducing-chainforge-a-visual-programming-environment-for-prompt-engineering-bc6910be01cf)和 [0.1.0 制品](https://pypi.org/project/chainforge/0.1.0/)证明可视化跨模型／prompt 对照在 5 月已存在。当日 v1 §§4–5、7–9 补实现说明及定性使用研究；不把用户探索行为视作生产评测可信度或统计证明，不再按工具首发入选。
- 原日榜仍须与邻页分开：月目是 8360 条按月份的索引，不列当日三栏。CDX 查 09-19 至 24 的 `/list/{cs,cs.CL,cs.LG,cs.AI,cs.CV,cs.DC}/recent` 存在捕获，经重试取总榜两次、CL/LG/AI/CV 各一；均只显示 Fri 22 的前 25 条，当天对应总项数分别 405/59/103/79/90。[cs.DC 20230922221820](https://web.archive.org/web/20230922221820id_/https://arxiv.org/list/cs.DC/recent) 实取 39,678 bytes，SHA256 `a27984459db0337bbed21cf82f7f837dd966112eb1540333b240e21634d0dec7`，55 条中的 1–25 仅含 Fri 22、Thu 21、Wed 20（最后仅前 7/11）。六个分类/总榜的 `pastweek*` 同期 CDX 重试成功并为空；cs.DC `skip=25&show=25` 与 `skip=50&show=25` 的精确请求也空，回放实际跳到 2024 年或超时。缺的是目标日的同期 HTML、续页或能确认栏目显示日的官方邮件，不能用邻页、索引、超时或错年回放代签。
- 上述五项的确版日期： [08872](https://api.datacite.org/dois/10.48550/arXiv.2309.08872)、[08978](https://api.datacite.org/dois/10.48550/arXiv.2309.08978)、[09055](https://api.datacite.org/dois/10.48550/arXiv.2309.09055)、[08952](https://api.datacite.org/dois/10.48550/arXiv.2309.08952)、[09403](https://api.datacite.org/dois/10.48550/arXiv.2309.09403) 的原始 v1 Submitted 在 09-16 至 09-18 00:01:24Z，所有登记最晚界为上面各项所列 09-19 UTC；不授早于 arXiv 的全球首公开。主线程对五份确版证据给独立回执，作者已写日报 §3–4；整日来源停点和最终 Books 判断需另核。

## 独立来源与最终判断

- 非作者从相同的分类、题名条件与 `all:"language model"` 重取 Atom XML，HTTP 200、310,857 bytes、`totalResults=134`、134 个 `entry`、限 150，从 0 即到末页；它仍是提交区间，不是当窗出版号段。对保存的近期榜原始 HTML，两个 CS 各 25 条，均是 Fri 22 的 405 条中的首屏；LG/AI/CV 的实际段头同日，分别只取 103/79/90 中的 25 条；DC 25/55 的最后只是 Wed 20 的前 7/11。未重新取得 CL 的实体页面或任何 Tue 19 续页；不从其缺失推断该栏为空。
- 以 Anthropic 正式发布页核 RSP 首版日期及其与同日组织治理文章的分责；后者不提供可执行模型保障，保持排除。已核 Bard 原发刊日和产品内容，没有可独立采用的协调机制或可靠性数据；2026 补注不参与判断。ChainForge 0.1.0 的同作者制品 PyPI 原始日期为 05-18，作者功能公告为 05-23；九月的实现说明和定性使用反馈不能作为工具首次出现。复用原范围核查对 EgoTV、剪枝代理和领域直接应用的处置，不按标题全量重扫该 134 条。§2 所列已检查的部分只覆盖相应入口，未重验全企业旧档。
