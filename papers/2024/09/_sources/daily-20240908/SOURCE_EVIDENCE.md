# 2024-09-08 Daily 原始筛选记录

北京时间 2024-09-07，对应 `2024-09-06T16:00:00Z` 含至 `2024-09-07T16:00:00Z` 不含。候选和 Books 决定见 [Daily 正本](../../08/README.md)。

## arXiv 公告回放与迟到注册

[当时的官方公告规则](https://github.com/arXiv/arxiv-docs/blob/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)没有周五 EDT 晚的公告。北京时间周六覆盖 EDT 周五中午至周六中午。公布标签 Friday, 6 September 的常规批次可在北京时间周五核到。劳动节例外只调整同一周早段的周一 EDT，不把周五公告搬入周六。[官方 Labor Day 公告](https://blog.arxiv.org/2024/08/29/attention-authors-temporary-changes-to-announcement-schedule-due-to-labor-day-holiday/)

| 原始回放 UTC | HTML 内页 | New / Cross / Replacement | bytes、SHA-256 |
| --- | --- | --- | --- |
| [09-06 01:53:25](https://web.archive.org/web/20240906015325id_/https://arxiv.org/list/cs/new)、[09-06 08:58:21](https://web.archive.org/web/20240906085821id_/https://arxiv.org/list/cs/new) | Friday, 6 September 2024，目标窗口前 | 318 / 42 / 205 | 1,655,167；`1282343e6683546a3fe16f0025e27a031de5a85efd1a3744bf7c1cc8ee3b69ad` |
| [09-07 07:56:56](https://web.archive.org/web/20240907075656id_/https://arxiv.org/list/cs/new)、[09-07 14:39:12](https://web.archive.org/web/20240907143912id_/https://arxiv.org/list/cs/new) | Friday, 6 September 2024，两个目标窗中回放 | 318 / 42 / 205 | 1,655,233；`b00a8a9973a09962bbb0883a0842899a6804decf9b8ff863bcd955f878bc2d6a` |
| [09-09 11:12:15](https://web.archive.org/web/20240909111215id_/https://arxiv.org/list/cs/new) | Monday, 9 September 2024，下次常规批 | 261 / 37 / 198 | 1,473,487；`67b1b627a05728fdefadc32300e9b194dbfe711fc6c15768b34aafeca241e2e0` |

四份 Friday 回放按原 HTML 中标有 `itemN` 的主条目提取，比较有顺序的 `栏名<TAB>原榜序号<TAB>首个摘要链接 ID`，不混入摘要/备注中的引用，连行 SHA-256 为 `13844e7d9462d2c0d543998b3f378023194b3f7bf83807f463c2e05b956ed0c8`。565 个主条目位置与身份均相同。探测本窗之后的 09-08 UTC 08:10:48 回放返回 HTTP 429，未作为零计数证据。

[DataCite 项目注册时间切片第一页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-09-06T16%3A00%3A00Z%20TO%202024-09-07T16%3A00%3A00Z%7D&sort=registered&page%5Bsize%5D=100&page%5Bnumber%5D=1) 使用 `client-id=arxiv.content`、`registered:[起 TO 止}` 与 `sort=registered`，每页 100。翻到第 5 页为空。相邻 09-06、09-08、09-09 北京日期段的搜索总数为 484、0、684，仅作边界对照。

| 页号 | 实际 DOI 数 | 响应 SHA-256 |
| --- | ---: | --- |
| 1 | 100 | `d5d87a9af14c5be4d6f50a1a86abf7d1862fe311761c3bb18364e2c3ea87f771` |
| 2 | 100 | `4cdc91870a48ce2b8e75bc945d7ba603e841d44e6fcec04435b1e5dcecd97807` |
| 3 | 100 | `824f90ba0c87bc5fa8cd6badbc3dccbbc991eff1e679f5a350be861234409818` |
| 4 | 52 | `eb3cd5946e058b34468808758b14391b4a807fe9dccb17f46dbb930c48404d13` |
| 5 | 0 | `7e51cf686591e34274021cb0b2fbaaca3a9bf7e18779784721e3f58365b49bca` |

352 条注册记录均为唯一 DOI，原 UTC 注册段为 `2024-09-06T17:19:02Z` 至 `2024-09-06T17:33:37Z`。按 `subjects` 与 12 个应查分类的集合取交，108 条全部在窗口前 Friday 原榜，98 New、10 Cross；没有未匹配项目分类 ID。同日之后的 Monday Replacement 亦不还原为新首发，三条项目分类 DOI 在周五作为 New、后作为 Replacement。其他 244 条不属于本清单分类；其中 47 条也在窗口前 CS 原榜，197 条不在该 CS 切片。对 197 条不做全学科论文审阅。

- **迟到登记正例。** [2409.03682v1](https://arxiv.org/abs/2409.03682v1) 为窗口前原榜 New #286，DOI 原注册 `2024-09-06T17:30:29Z`；[2409.03555v1](https://arxiv.org/abs/2409.03555v1) 为 New #243，注册 `2024-09-06T17:25:19Z`。当窗登记晚于两篇证实已公开的回放，不产生本窗材料。
- **类别边界。** 原查询最前列的 `2409.03747`、`2409.03418` 分属量子物理及天体物理，没有项目分类交集；不以仅能打开摘要作准入。未按宽榜重审 565 篇。主题定点包括语言模型训练、表示/量化、视觉/机器人、推理并行和 Agent/RAG，没有版本或发布日期需要在本窗单独转正的具名例外。

## 具名产品、实现与代表性排除

| 身份和原件 | 实际停止位置和处置 |
| --- | --- |
| [OpenAI Python 1.44.0](https://github.com/openai/openai-python/releases/tag/v1.44.0) | GitHub 时间线 `2024-09-06T17:23:27Z`，[PyPI 工件](https://pypi.org/pypi/openai/1.44.0/json)最早上传为 `17:23:59.684466Z`，均属北京时间 09-07。原[完整变更补丁](https://github.com/openai/openai-python/compare/v1.43.1...v1.44.0.patch) 43,252 bytes、SHA-256 `7d15882324f067ba00265c4416640e9a51c15c972cd770351381775c814e87ad`。从入口专属 Python 型别收敛为共用请求 `auto/static` 和结果 `static/other` 分型，既有判别值和已发布的切片参数角色仍在；文档澄清 file_ids 非空时策略才适用，未给服务端切片算法/检索质量变化。旧具名 Python import 的迁移是 SDK 局部边界，不列研究候选。 |
| [GLM-4 #550](https://github.com/zai-org/GLM-4/pull/550#event-14164959956) | 公开 PR 创建 `2024-09-06T09:38:36Z`，head `1c2676415c213f534161da6ecc1d4b2de5be8caf`。主干合并 `2024-09-06T17:00:29Z`，SHA `5fe70a075b2eb3013103a724630b6ee32dd87904`。逐文件比较的技术范围见下。 |
| [DeepMind Causal Multibaker Maps](https://deepmind.google/research/publications/98247/) | 机构原日期为 09-07，正文研究物理时间箭头及可逆离散模型。作者系模型研究者与页面日期均不改变研究对象，不作为 AI 系统材料。 |
| [Groq LLaVA v1.5 preview](https://console.groq.com/docs/legacy-changelog#september-3-2024) | 当日聚合传述的 preview 对应 09-03 官方原变更日志。同一 LLaVA 底座与后来对外服务角色分开，本窗不重计。 |
| [书生·济世](https://finlab.tongji.edu.cn/news/2024-09-05-shusheng-jishi-platform/) | 联合团队发布原件明确 09-05 下午，09-07 是会后回顾。用已知继续预训练、微调和检索做特定行业，不由报告日期另立本窗候选。 |
| [心辰 Lingo 的合作方投资者披露](https://static.cninfo.com.cn/finalpage/2024-08-30/1221082920.PDF#page=2) | 已有 08-30 同身份公司披露；09-05 会程在线发布线索核 [官方参会手册](https://static.inclusionconf.com/static/images/sc.pdf)相应论坛。闭幕汇总不证明 09-07 首发；未取得可采用的当天训练或系统对照。 |
| [DeepSeek-V2.5](https://www.deepseek.com/en/news/deepseek-v2-5/) | 发布日 09-05，[模型原代码目录](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)权重工件 09-05T12:13:09Z，随后 tokenizer 09-06T05:04:45Z 和三次卡片更新 UTC 09-06 05:41–10:33。转北京时间仍在窗前。 |
| [Claude Enterprise](https://www.anthropic.com/news/claude-for-enterprise) | 相关部署配置是 09-04 已有公告，09-07 周末传述不能用作新模型或数据隔离的独立证据。[Python 发行](https://pypi.org/project/anthropic/#history)所见相邻 0.34.2 最早为 09-04T17:55:40.669739Z，本窗无上传。 |
| [Qwen2-VL 代码时间切片](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-06&until=2024-09-09) | [MTVQA 更新](https://github.com/QwenLM/Qwen3-VL/commit/51cad77c064022db9ab5e9e670d61070278e7e36)原带时区 09-06 16:43:06+08，授权及容器合并也在该日。下个具名文档是 09-09。该查询止于主干可见时间段，不等同分支扫描。 |
| [MiniMax Video-01](https://www.minimax.io/news/video-01) | 09-07 传述不是 08-31 伙伴日原产品及 09-02 回顾二次发布。现行 API 迁移字段不能证明早期国际站/接入接口时点。 |

### GLM-4 精确实现与同族边界

[主干首父](https://github.com/zai-org/GLM-4/commit/e058a509dad11333ade4a4d3e7e402b63d045587)、[合入 diff](https://github.com/zai-org/GLM-4/commit/5fe70a075b2eb3013103a724630b6ee32dd87904)、[合入仓库的旧使用说明](https://github.com/zai-org/GLM-4/blob/5fe70a075b2eb3013103a724630b6ee32dd87904/finetune_demo/README.md)均能核对。主干 merge 与已公开 PR head 的 `finetune_vision.py` 均 20,294 bytes，SHA-256 `8e812b0561b1f4d09be5add7ecca5e0848ce354e0a67090c867d890fa1d1c357`。代码没有第二次发明冻结机制。

在合并版，`finetune_demo/finetune_vision.py` L133–185 从 YAML 至 `FinetuningConfig.from_dict`，最终 `return cls(**kwargs)`。新增 `freezeV: bool` 无默认值；L451–456 在模型加载后、建 Trainer 前，true 才给 vision 参数设 `requires_grad=False`。开关只表示这组参数不求梯度，没有切 `eval()`、跨模态 forward 或引入不同 SFT 任务。原 [示例 YAML](https://github.com/zai-org/GLM-4/blob/e058a509dad11333ade4a4d3e7e402b63d045587/finetune_demo/configs/lora.yaml) 1,183 bytes，SHA-256 `9f08d0754c2a6957e6eb299e8980718207a26972660559717c76c692433fed90`，没有该字段；[合并后的示例](https://github.com/zai-org/GLM-4/blob/5fe70a075b2eb3013103a724630b6ee32dd87904/finetune_demo/configs/lora.yaml#L8) 1,198 bytes、SHA-256 `dca6ec204c7f73a143dfc9be6e94c5c57d3f2dd413446313e9cdb409497eefb9`，加入 `freezeV: True`。沿用缺键且原先有效的自有 vision YAML 时，直传构造缺键；新示例本身不缺键。这里只依据静态代码与样例作局部兼容判断，无训练、显存、性能或 PEFT 各模式运行验证。

## 目录查询和精确恢复

- [Seed 官方论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)按 UI 使用 `x-tt-locale: US`，页标 0/20/40，19/18/10 条，共 47，`total=52`。能看到 09-03 范围外和 09-13 Seed-Music，二者之间没有返回其他项目。[2024 博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true)实收页 0 的 10-11、12-12 两条，页标 20 无结果，字段仍为 31。缺历史条目的范围以项目正文 §5 为准。
- [Google Research 年筛](https://research.google/pubs/?category=2024)报告 730 条/49 页且没有日级筛选。当前条目序并非某完成日期的可靠完整倒序；本次使用前页、具名方向时间定点与 DeepMind 自己的相邻目录，精确本日基础物理条目已关闭。FAIR 的完整旧研究目录还需原机构可见记录。
- DeepSeek、Qwen、GLM、ERNIE 的 GitHub REST 时段查询均 403，另读公开主干嵌入 JSON 取得 Qwen、GLM 的具名提交和时间，以及 DeepSeek、ERNIE 在该切片的空列表。其用途止于所列仓库和分支，不以任何失败响应解释“无提交”。Kimi 的 Mooncake 仓库 `main` 路由未给受检时期，平台日志和文章的日期结论不从代码入口推定。
- MiniMax 新闻 API 的 en、zh 第 8 页各 6 条，第 9 页各 5 条，第 10 页为空；第 9 页英文最低 2025-02-09 UTC、中文最低 2024-10-23 UTC。中文索引同主题回顾条目迁移字段为 2024-10-30，独立原文发布字段较早。现行 API 与旧域同期回放的区别不能只凭同名页面日期断开，保持可恢复的具名缺口。

## 论坛与后到工件的归属

[2024 外滩大会原手册第 8 页](https://static.inclusionconf.com/static/images/sc.pdf#page=8)列出 09-07 09:30–12:00 上海 C6「超越平面思维，图计算让 AI 洞悉复杂世界」，共同主办为蚂蚁集团、CCF 数据库专委会、机器之心。手册 PDF 6,367,896 bytes，SHA-256 `46adb862a01e6d813f67be628c4abf4fe3691e9633ea080eff988717d8324f64`。[共同主办方署名整理](https://finance.sina.com.cn/tech/roll/2024-09-12/doc-incnwmeq7728859.shtml)于 09-12 记该论坛梁磊「构建知识增强的专业智能体」公开讲述 KAG，提及原文本块与关系图的互索引、符号引导的分解和检索、概念对齐。仅作为讲话主题和披露边界，未验证现场实现、对照或更早原稿。整理中还把可调检索比例表述成后续版本计划。原微信回链在本次出现 `wappoc_appmsgcaptcha`，直接停止；此前已读署名整理不用于替代当日演讲原件或技术验收，不追同一材料其他入口。

[独立后到预印本 v1](https://arxiv.org/abs/2409.13731v1)原提交 `2024-09-10T02:00:28Z`，[arXiv DataCite](https://api.datacite.org/dois/10.48550/arXiv.2409.13731)最晚界 `2024-09-24T03:14:20Z`，现有两字段只证整个可能区间已在本窗之后，不能收窄救成某一天；后到的 [作者 KAG 仓库](https://github.com/OpenSPG/KAG)与 [11 月讲师培训](https://www.ccf.org.cn/Activities/Training/TF/2024-11-06/835859.shtml)另有公开角色。后续相应日期须只在原榜或同等证据确定时按真正差额处理，不复用 09-07 回顾里的厂商指标。
