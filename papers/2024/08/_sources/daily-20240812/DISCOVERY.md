# 2024-08-12 Daily：来源与日期定点记录

- **窗口：** 2024-08-11 ～ 2024-08-11（北京时间；周日）。核查时间 2026-12-03T04:24:48+08:00。
- **范围：** 仅 14 条每日路线、会期/产物两个实际线索；不加载每周来源，不恢复暂停的 Hunyuan 或不可安全分割的替代内容，也不扩扫 OpenReview、AI for Science 或其他日期。查询只用相邻日期作为目录终止和首次/版本归属的核对，不引入窗外候选。
- **目标日筛选：** 浏览目录的日期夹点；可检索的来源再用官方域名加 `2024-08-11`、`August 11, 2024`、`2024年8月11日`，按架构/训练、长上下文、推理/部署、Agent、多模态与评估主题定点补漏。只以官方当日原件或可核的同家族版本作判断；搜索结果止于已有命中及日期/来源可核范围。当前页面和搜索没返回历史材料，不能单独证明历史无活动。

## 每日入口与停止范围

| 来源 | 检查的入口和实际停止位置 | 判断 |
| --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [News RSS](https://openai.com/news/rss.xml) XML 的有日期条目。转 BJT 后 08-08 GPT-4o System Card → 08-13 SWE-bench Verified 之间无 08-11 研究条目。补线命中 [GPT Actions library – Google Drive](https://developers.openai.com/cookbook/examples/chatgpt/gpt_actions_library/gpt_action_google_drive) 官方 08-11 页面，读介绍和已有 Actions 的接入范围后停止。 | 现有工具接口的特定接入示例；未提出新调用契约、执行/验证机制或可比证据，不评分，不因归档页现存而假定历史 API 行为。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News](https://www.anthropic.com/news) 已返回目录，定位当时可见的 `publishedOn` 字段与 [08-08 模型安全赏金披露](https://www.anthropic.com/news/model-safety-bug-bounty)；做 Claude/模型/可靠性目标日定点补线，止于当前目录与可核原件。 | 近邻条目在窗外，未见当窗具名主题原件；不宣称恢复历史全站。 |
| SRC-GOOGLE-AI | [DeepMind Research](https://deepmind.google/research/)、[Google Research Publications](https://research.google/pubs/) 目标日期+模型/训练/推理/多模态补线；[8 月博客归档](https://research.google/blog/2024/08/)当月页面日期为 08-09、16、21（两项）、22。当日的 Gemma Scope 文件线索按下节定点。 | 有文件上传史，公开日未定；归档博客不是论文库的替代覆盖。 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 和官方域名 08-11、语言/多模态研究补线，定点至 [MuTox 作者页](https://ai.meta.com/research/publications/mutox-universal-multilingual-audio-based-toxicity-dataset-and-zero-shot-detector/)与同名 ACL 正式稿、arXiv v1/v2 精确版，见下节。 | 作者索引当日落窗，但论文为早稿同家族且没有确认的本窗实质增量。 |
| SRC-QWEN | [Qwen 博客](https://qwenlm.github.io/)与[官方 RSS](https://qwenlm.github.io/blog/index.xml)，查日期条目到 [Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/) 08-08、[Qwen2-Audio](https://qwenlm.github.io/blog/qwen2-audio/) 08-09 后已越过本窗至下一期。 | 两条按其原日期处理，不搬到 08-11。 |
| SRC-DEEPSEEK | [官方首页](https://www.deepseek.com/) 和 [DeepSeek 版本记录](https://api-docs.deepseek.com/updates/)当时的日期段，08-02→09-05，结合官方域名与组织目标日期的架构/效率补线。 | 没有具名当窗机制/报告命中；版本记录只提供已列发布。 |
| SRC-MOONSHOT | [Kimi 官方更新](https://platform.kimi.com/blog/posts/changelog) 2024 年可见条目夹点 07-31→08-28；同查 [MoonshotAI](https://github.com/MoonshotAI) 与平台域名的目标日、长上下文/Agent 补线。 | 没有具名当窗原件；不把组织现有仓库逐个翻历史。 |
| SRC-TENCENT-HUNYUAN | 授权明确暂停，本日未加载官方 Research、GitHub 或不可拆分的替代内容。 | 明示范围排除，未查不作零命中。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 是现行目录；核 [发布记录](https://docs.z.ai/release-notes/new-released)已返回的模型条目，并在 [zai-org](https://github.com/zai-org)、Research 与文档域名作 08-11 GLM/训练/推理补线，不将晚近条目回填。 | 现有列表不能推出 2024 历史全量；未留下需恢复的具名当窗材料。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)后台出版年过滤 `article_type=1&publish_year=2024&count=20&order_desc=true`：[游标 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)→20→40（英语载荷 19+18+10；末页 `has_more=false`，`total=52`）。游标 20 的可见出版范围 BJT 05-02～10-02，其中无 8 月日期。另查 [Research](https://seed.bytedance.com/en/research) 及 `article_type=2` 中英博客首段（各 2 条，首段最早 10-11）；博客游标 20 的中英 HTTP 200 均无 `sub_article_list`。放大到 `count=100` 仍返回首批相同量与游标，中文 locale 的论文游标 20/40 无列表字段；目标日期和系统主题补线未见具名原件。 | 论文实际实收 47 与目录计数 52 不等，勿推断五条的身份、公开或日期；博客年龄边界也未完全闭合。终态保留为来源限制，不把响应空或更大 count 当全覆盖。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)现有入口；[千帆文心历史记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年8月)查该月完整标题段，08-08 至 08-14 无 08-11；[ERNIE Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=100)返回当前可见发布，时间不在本窗。 | 未见具名当窗原件。 |
| SRC-XIAOMI-MIMO | [MiMo 研究站](https://mimo.xiaomi.com/)、[组织仓库 API 前三项（创建时间升序）](https://api.github.com/orgs/XiaomiMiMo/repos?type=public&sort=created&direction=asc&per_page=3)，首个 MiMo 仓创建 2025-04-26 UTC。 | 该技术来源的出现晚于本窗；不泛查小米其他产品。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)（重定向至 `www.minimax.cn/blog`）、[英](https://www.minimax.io/blog)技术博客，[Agent Tech Blog](https://agent.minimax.io/docs/techblog)转至 Code Research，以及[组织仓库按创建时间升序首页](https://api.github.com/orgs/MiniMax-AI/repos?type=public&sort=created&direction=asc&per_page=6)；可见较早技术锚点是 2025-01 MiniMax-01，另作目标日官方域名补线。 | 未见当窗具名原件，不因技术档案较新而宣称公司当时不存在。 |
| SRC-ARXIV | 见下。 | 无当窗常规新公告批次，不筛旧榜。 |

## arXiv：同一 Friday 公告，不扫旧榜

[当窗回放](https://web.archive.org/web/20240810161914id_/https://arxiv.org/list/cs/new) CDX 记录为 UTC `20240810161914`，在 BJT 08-11；同 [相邻回放](https://web.archive.org/web/20240809160548id_/https://arxiv.org/list/cs/new) 的 `AOT3MDUNSRLUJMPRYSK5ODRCRXUES2HR`，见 [CDX 时间与摘要记录](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240809&to=20240811&filter=statuscode%3A200&fl=timestamp%2Cdigest&output=json) 与[月度原件入口](../ARXIV_ARCHIVE_RECOVERY.md#周末公告旁证)。保存的同摘要原榜三段均写 Friday, 9 August 2024：New 294 / Cross 43 / Replacement 241，全是相邻日旧榜。初查直接回放一度超时；独立复核已用当窗回放直接取得正文，复算同样的日期与三段数。日期只认原件标题，抓取时间不是公告时刻；不把超时或现有 API 空页当无公告。

时代 [arXiv 排程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)区分纽约周末公告和北京时间自然日。[DataCite 精确窗](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-08-10T16%3A00%3A00.000Z%20TO%202024-08-11T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1)以 `client-id=arxiv.content` 检查登记，返回 `total=0`、无后页；不以它排除未登记作者稿、任意修订或其他机构事件。不另将 Friday 的分类与各主题重复计数，也不据此跳过具名机构线索。

## MuTox 与 ACL：只判定具名版本

[Meta 08-11 索引原件](https://ai.meta.com/research/publications/mutox-universal-multilingual-audio-based-toxicity-dataset-and-zero-shot-detector/)及 [Findings DOI 与正文](https://aclanthology.org/2024.findings-acl.340/) 是同一材料家族。 [arXiv 记录](https://arxiv.org/abs/2401.05060v2) 实际有 v1 2024-01-10 和 v2 2024-06-27 两条（所列是提交时间，不用作正式发表时刻）。

关键反证是 [v2 精确 PDF](https://arxiv.org/pdf/2401.05060v2) 而非摘要页字段：摘要页仍描述 21 语种与早先更强的 AUC 概括，v2 PDF 已显示 30 语种、强文本基线结果大致相当以及独立针对词表基线的评价标题。对 [ACL 正式 PDF](https://aclanthology.org/2024.findings-acl.340.pdf)的 PDFKit 逐页文本比较，在忽略 arXiv/会务页眉与页码后，摘要页、对应的 §4–6 主要对照与表 4/5 等文字一致；个别页的行序和脚注布局有差异。经核的核心变化早在 6 月 v2，不读取或复述正文中的风险内容，也不由 30 语种标注推断全部支持语种或生产安全。关停理由是同源版本无本窗新证据，不是认为这种评估没有研究价值。

会务线索仅核 [官方日程](https://2024.aclweb.org/program/)、[教程页](https://2024.aclweb.org/program/tutorials/)和上述论文；08-11 是登记、教程与接待，08-12 起有首批主会/Findings 场次。正式稿页眉的 08-11～08-16 表示会议期，不是所有论文的首次公开日。未扫描整届会议、评审或论文全文列表。

同一 [Meta FAIR 2024 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)的第二个 08-11 条目 [LM Transparency Tool](https://ai.meta.com/research/publications/lm-transparency-tool-interactive-tool-for-analyzing-transformer-language-models/)作定点补查。实际获取 [arXiv v1 9 页](https://arxiv.org/pdf/2404.07004v1)及[会议演示稿 10 页](https://aclanthology.org/2024.acl-demos.6.pdf)，逐页提取正文定位同一可视化的数据流与归因机制、组件筛选和 OPT 示例。正文相关段相同，排版/图说明提取顺序变化不构成本日技术修订。该条是同族出版，按本次新增证据边界关闭，不计候选或改 Books。

## Gemma Scope 权重日期

两条支系是同一家族的具名产物，所需的证据是窗内**对外可取**，不是文件写入时刻。用作者组织的固定树与卡逐点复核，不下载权重、不运行模型，也不把不同日期的论文证据混入：

- **9B Gemma 2 IT residual SAE**：[08-07 固定树](https://huggingface.co/google/gemma-scope-9b-it-res/tree/20637817070294396de38dfa42d0bedd9d3f4f41)仅 `.gitattributes` 与 README；[作者提交记录](https://huggingface.co/google/gemma-scope-9b-it-res/commits/main)显示 08-11 09:31–09:38Z 权重批次，其中 [`0c2c31e5`](https://huggingface.co/google/gemma-scope-9b-it-res/commit/0c2c31e5e7f9dcd6fc3c43ee28fc3823ac113fe0)在 09:38:13Z。[10:14:24Z 卡](https://huggingface.co/google/gemma-scope-9b-it-res/blob/1828c4a6d272c1484a62aaf178b488f3b3362e38/README.md)明确是 IT residual；[10:45:45Z 树](https://huggingface.co/google/gemma-scope-9b-it-res/tree/e86af97a5b6fbbccca28ab654f2fda1b0768f770)含第 9、20、31 层及 LICENSE，以上时间折为 08-11 BJT。固定树检验示例覆盖，不能据此理解为所有层或所有子层。
- **2B Gemma 2 PT MLP transcoder**：[08-07 固定树](https://huggingface.co/google/gemma-scope-2b-pt-transcoders/tree/5a81b10d9988af30a58037ad845d7f68d3599e91)同样只有元数据与卡。[提交 API](https://huggingface.co/api/models/google/gemma-scope-2b-pt-transcoders/commits/main)见 08-11 上传批次，[10:45:08Z 树](https://huggingface.co/google/gemma-scope-2b-pt-transcoders/tree/2d88533052b2e43631f527fa34ddecec7048b089)已有层路径与 LICENSE；此时[固定卡片](https://huggingface.co/google/gemma-scope-2b-pt-transcoders/blob/2d88533052b2e43631f527fa34ddecec7048b089/README.md)仍写上传中。[移除提示的更新 `cd730482`](https://huggingface.co/google/gemma-scope-2b-pt-transcoders/commit/cd730482f92238c0de9bb783d4ba9ae4c9e8ba93)为 08-11 19:33:15Z，即 **08-12 03:33:15 BJT**。卡片更新也不能独证此前不公开。
- **交叉日期**：[DeepMind 的 07-31 发布](https://deepmind.google/blog/gemma-scope-helping-the-safety-community-shed-light-on-the-inner-workings-of-language-models/)对应基础 SAE。作者主卡 [08-02 状态](https://huggingface.co/google/gemma-scope/blob/a6493eac591c7ae3a9c2edbcbb8cbc34feb641ce/README.md)无这两组权重链接，[08-12 12:16:27Z 状态](https://huggingface.co/google/gemma-scope/blob/6b04070b88f2613f44f86f6859fb477fca8b0989/README.md)两组均列明。Wayback 按 20240811 定点查 [9B 卡](https://archive.org/wayback/available?url=huggingface.co%2Fgoogle%2Fgemma-scope-9b-it-res&timestamp=20240811)和 [2B 卡](https://archive.org/wayback/available?url=huggingface.co%2Fgoogle%2Fgemma-scope-2b-pt-transcoders&timestamp=20240811)，返回最近抓取 20240812021845 / 20240812023015 UTC；卡片抓取不是权重可见性日志。只保留固定身份和边界，不以现在能访问旧 hash 推定仓库在 08-11 公开、权重完整可取或模型效果。本窗停止；接续需可定到 08-11 BJT 的作者公开说明、托管方可见性记录，或当时可公开访问的精确权重树/下载证据。

没有经核实的当窗候选或 Books 修改。没有把范围外来源、论文正式收录或待补首公开日期转成候选。
