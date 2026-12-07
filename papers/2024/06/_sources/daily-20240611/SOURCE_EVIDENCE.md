# 2024-06-11 Daily 来源与证据

北京时间 2024-06-10 自然日，对应 UTC [06-09T16:00:00Z, 06-10T16:00:00Z)。仅核本窗，跨日定点用于判断确切身份、最早可证公开日期与同族角色。来源入口状态和对应外部重开条件见 [日报](../../11/README.md#5-缺口与下一步)。

## arXiv 原榜与辅助查询

- [入口 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20240609160000&to=20240610155959&output=json&filter=statuscode%3A200)（窗口内的 HTTP 200 原始捕获列，96 个记录）用来找实际榜态。窗口早段 [06-09 16:12:55Z](https://web.archive.org/web/20240609161255id_/https://arxiv.org/list/cs/new) 仍是 Friday 07 June 394/54/398；当日 [06-10 03:12:00Z](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new) 与 [06-10 15:31:27Z](https://web.archive.org/web/20240610153127id_/https://arxiv.org/list/cs/new) 原回放均 HTTP 200，解码 2,225,111 B，SHA256 `590f7838f17ca45764d88ee68c99d9924af7b2547d12cf3fd79582ad2be2ed8b`。Monday 10 June 页面有 370 New、48 Cross 和 313 Replacement，731 个 arXiv ID，无同 ID 重复。榜位保留其原栏；Replacement 的显示编号接 Cross，不能按整数推版本。
- [官方 OAI UTC 日页](https://oaipmh.arxiv.org/oai?verb=ListRecords&set=cs&metadataPrefix=arXiv&from=2024-06-10&until=2024-06-10) 抓取完整 XML，443 records，无 resumptionToken，为索引时钟，不替代公告。 [DataCite 单页](https://api.datacite.org/dois?query=registered%3A%5B2024-06-09T16%3A00%3A00Z%20TO%202024-06-10T15%3A59%3A59.999Z%5D%20AND%20prefix%3A10.48550&page%5Bsize%5D=1000) 返回 meta 787 总量、1 页，均 `findable` / `arxiv.content`，含 New+Cross 全部 418 个明确首次 arXiv 公告 DOI。其余 369 条非这两栏，为跨学科查漏线索。用 foundation/language model、diffusion、transformer、attention、加速器和 quantization 检查剩余标题，.04593 分子合成、.05008 湍流领域、.04740 扇区视图通信，均不纳。 .04633 是窄语音谱图上采样经验条目，未见可与本期语言/生成运行机制独立比较的切口。当前版仅查身份、version history 和撤回状态，版本变化不回填当时结论。
- 原始主/交叉类别标签中的 CL/LG/DC/AI、CV/RO、AR/PL、OS/PF、IR/MA 及定点 stat.ML 合计圈出 309 New、30 Cross、258 Replacement 作为宽入口，和主题语义筛选分开。按训练数值与数据、并行与状态、语言推理和评价、多模态表示与生成、VLA、RAG/Agent 分组，优先实际方案变化、控制与反例，主题外只对明确相关语义留点，未将这些数字视为逐条精读或“有效贡献”。当前入稿纸项 78 个均走原固定版本，20 项 Replacement 有双版实际比较，MeLFusion 另比确切原页，当前 abs 78 个可读取，未见正式撤回标识；不能从当前 abs 补造原首次公开。
- 代表性排除。New #1 为两页普通补丁生成任务，摘要没有能把审阅建议与可执行变更、独立测试和预算鉴别的证据；#7 原榜已标文本重叠，系统痛点命名和泛案例并非运行契约；#9、#119、#193 分别为医疗、法域和天气模型应用，未带来直接的项目主线证据；#31 原文用文字到图像能力做相似性类别代理，未证新的图文模型训练/读取接口；#97 反编译仅身份记录，不采用可运行逆向辅助内容；#280 任务涉分子设计，不采用相关材料；Cross #371 领域目标识别、#382 以语音模仿为主要目标，#402 作者工作早期语音身份且研究重点同类，均不采用；Replacement #716 计算化学不采用。药物/病理、特定行业预测、识别监视或不安全方法不继续正文审阅。
- 具有版本信号的排除抽查。R430 的同人口变更以表述和附带图符为主，旧主实验仍支持原范围；R466 的正文数段对照实质未变（便于阅览的格式整理不能替新成员/损失）；R475 只保风险隔离身份；R476 主比较位置不变，差异是定位和表述；R726 实质近乎相同。未把未纳报告的类别全集当待办，也未声称全部 Replacement 正文逐项复读。

## 独立发现后的定点复审

- MeLFusion 的 [04-21 作者页](https://web.archive.org/web/20240421020155id_/https://schowdhury671.github.io/melfusion_cvpr2024/) 解码 26,601 B，保 frozen inversion / visual synapse、数据和 FAD，原 Paper/arXiv anchor 当时无链接。[同期会议 CVF 目录](https://cvpr.thecvf.com/Conferences/2024) 写 proceedings 可用日 06-11，托管 PDF Last-Modified 存放日与公众发布时间不同，创作者 06-02 视频也未在所取得材料中提供相同定量对照。只采现有 v1 §§5.1/5.4 Tables2/6 和精确对照，按同家族重要补证，不复评。
- 将 N32 .04443、N41 .04464、N77 .04531、N158 .04693、N197 .04772、N211 .04801、N354 .05085 的确切当时正文、受控对象及界限补至 §§3–4。现有 N33 概率控制、N313 图关系、N366 动态视觉聚类按原篇纠正。
- R490 2311.09204 的 v2 已给相同计划分支/0.125s、7s、11.7s，v3 文字和段落位置变化不足纳入，撤下本次候选。R451 v2 同时含 CAcc，R489 v2 含长度统计读数，R492 v3 已有长度相关性，R561 v1 已分 EU/EA 和人群，R719 v1 已证相同散度次序。逐版本更正保留结论见正文。
- CogVLM2 #89 延续 [06-07 报告的 #85 同家族](../../07/README.md#4-证据与知识整合)，这是不同输入兼容性事件，不重复给整个模型家族打分。

## 机构与具名事件限制

- OpenAI [RSS](https://openai.com/news/rss.xml) 当前合作项字段给 06-10 11:55Z，人事字段为 10:30Z。官方合作 [2024-06-10 18:56:12Z 原件](https://web.archive.org/web/20240610185612id_/https://openai.com/index/openai-and-apple-announce-partnership/) 的实际 JSON 含 hero 18:52:16.481Z、正文 18:52:18.283Z，正文将共享时点关联 [WWDC 官方开幕](https://www.apple.com/newsroom/2024/05/apples-worldwide-developers-conference-to-kick-off-june-10-with-keynote-address/) 10:00 PDT。RSS 字段与已得到的公开安排和支持材料不是同一角色，本窗无可用于肯定更早同核的当时稿。Apple PR、PCC 与 Apple 模型 ML 页最早可定位回放分别 18:54:28Z / 21:54:04Z / 22:19:24Z，谨慎交后窗。人事内容无模型或运行增量。OpenAI pip 邻版本 1.33.0（UTC 06-07）与 1.34.0（UTC 06-12），无同窗发行。
- Anthropic [六月十五日原新闻](https://web.archive.org/web/20240615035045id_/https://www.anthropic.com/news) 可以查本窗两侧；新闻条目的发布字段与页面编辑时间不同，技术公告看 06-06 13Z 与 06-12 16Z。Research 当前列表无可用的历史全日切片、API 与当时 pip 文件日期无本窗变化。DeepMind 论文及 Blog p10/p11 和 Google 年页可读，旧研究完整日切仍缺，Gemini/Vertex 的当时条目需要确切身份才关联。已知停止的材料没有查询。
- Meta 两个 Blog 当前日期前后的原回放正文（06-07 与 06-12），有界 Engineering June、Llama3 和 Llama Recipes/Cookbook 已查。Cookbook 的 `34e43a558b52` 对象 June 10 13:01 -0700（BJT June11），移除 Haystack 一项；另两条 PEFT 文档对象 June 10 23:23Z/23:30Z 同后一北京时间日。哪些对象当时公开须用 PR 或 PushEvent，未把其 Git 私有时间记本日。没有同时段 Meta/FAIR 研究目录。
- Qwen Blog 当前 p7 近邻先为 08-08，后为 06-07、06-06、05-11 和 04-25，p8 更早；当前 Qwen 主线日期筛不重算 Qwen2 已公开家族。DeepSeek 的 V2/LLM 时间筛、两 HF 公开 Git 和 API 05-17→06-14 均用实际入口，Research 历史不足。Moonshot 的技术日标 05-29→06-28，组织代码页面为身份补充，均不能推出整日无研究。
- 智谱 Research 主入口、News p4 和发布说明当前可读，GLM-4、CogVideo、CogVLM 目标窗口主线均看过，由兼容性信号追 CogVLM2 [公开 #89](https://github.com/zai-org/CogVLM2/pull/89) 和 [3c5352](https://github.com/zai-org/CogVLM2/commit/3c535281097e.patch)/[f09125](https://github.com/zai-org/CogVLM2/commit/f09125978c8c.patch)；公开打开 06-10T11:27:39Z，两个对象时间 11:24:29Z 和 11:27:18Z；以实际公开 PR 约束初始工件。11Z GH Archive 单小时过滤零不能当无发布结论。下一日合并 06-11 13:30:50Z。只判断正常输入兼容，不给可运行复现或远端安全承诺。
- Seed [类型1](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 19/18/10 实际 47，服务器 total 52；[类型2](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 2/0 实得 2，total31。offset 40 复验类型2仍为空。类型1 offset20 有 `PublishDate=2024-06-10T16:00:00Z` 的 [Vision Mamba](https://arxiv.org/abs/2406.07537) 和 [TiTok](https://arxiv.org/abs/2406.07550)，只属后日名录日期，不由此声称原论文首次公开。本窗真实标题和给定时钟无另外具名当期 Seed 技术事件。
- 百度 [旧文档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 06-09 的 `weight` 规则前一 BJT 日，仅已知公开文档身份，不把旧 SFT 条件当本日接口更新；SDK 的 0.3.15（UTC 06-06T17:35Z）及 0.3.16（UTC 06-14）夹住本窗。当前 Blog、站点地图和 ERNIE 主线可见内容无法复原组织技术日切。MiMo 来源不适用。MiniMax 双语 blog、News 8/9/10 当前卡位、Agent Tech 和 GitHub org 均有限，news 分页 URL 虽不同仍相同内容，拒绝拿无命中断言当期不存在成果。
- Together MoA 为 New #157 [原文](https://arxiv.org/html/2406.04692v1)，DOI 登记 06-10T01:41:43Z。官方博客显示 06-11，原回放最早找到 06-13 06:41:22Z；仓最早 [06-11 15:48:37Z](https://web.archive.org/web/20240611154837id_/https://github.com/togethercomputer/MoA)，仓 API 403 只限该入口停下。脚本/仓首次公开无法向本窗回填。用户暂停混元整个来源及已确认同一身份，已停 Google / OpenReview 保持停止，本窗未用替代路线。

## 候选精确原件和榜位

| 窗口角色 | 精确正文 | 独立辅助时钟和审阅主题 |
| --- | --- | --- |
| [New #5](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item5) | [2406.04350v1](https://arxiv.org/html/2406.04350v1) | 原登记 2024-06-10T01:33:45Z · 标准完成 · MULTIMODAL-GENERATIVE-PARADIGMS |
| [New #12](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item12) | [2406.04370v1](https://arxiv.org/html/2406.04370v1) | 原登记 2024-06-10T01:34:15Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #13](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item13) | [2406.04371v1](https://arxiv.org/html/2406.04371v1) | 原登记 2024-06-10T01:34:16Z · 标准完成 · TRAIN-SFT |
| [New #17](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item17) | [2406.04379v1](https://arxiv.org/html/2406.04379v1) | 原登记 2024-06-10T01:34:27Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #22](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item22) | [2406.04391v1](https://arxiv.org/html/2406.04391v1) | 原登记 2024-06-10T01:34:44Z · 深入完成 · WORLDVIEW-SCALING-LAW |
| [New #23](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item23) | [2406.04412v1](https://arxiv.org/html/2406.04412v1) | 原登记 2024-06-10T01:35:12Z · 标准完成 · TRAIN-RLHF |
| [New #28](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item28) | [2406.04426v1](https://arxiv.org/html/2406.04426v1) | 原登记 2024-06-10T01:35:31Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #32](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item32) | [2406.04443v1](https://arxiv.org/html/2406.04443v1) | 原登记 2024-06-10T01:35:55Z · 深入完成 · TRAIN-PRETRAINING |
| [New #33](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item33) | [2406.04446v1](https://arxiv.org/html/2406.04446v1) | 原登记 2024-06-10T01:35:59Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #41](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item41) | [2406.04464v1](https://arxiv.org/html/2406.04464v1) | 原登记 2024-06-10T01:36:25Z · 标准完成 · AGENT-RAG |
| [New #44](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item44) | [2406.04470v1](https://arxiv.org/html/2406.04470v1) | 原登记 2024-06-10T01:36:33Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #52](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item52) | [2406.04484v1](https://arxiv.org/html/2406.04484v1) | 原登记 2024-06-10T01:36:52Z · 标准完成 · TRAIN-PRETRAINING |
| [New #53](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item53) | [2406.04485v1](https://arxiv.org/html/2406.04485v1) | 原登记 2024-06-10T01:36:54Z · 深入完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #77](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item77) | [2406.04531v1](https://arxiv.org/html/2406.04531v1) | 原登记 2024-06-10T01:37:57Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #86](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item86) | [2406.04549v1](https://arxiv.org/html/2406.04549v1) | 原登记 2024-06-10T01:38:22Z · 标准完成 · TRAIN-PRETRAINING |
| [New #95](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item95) | [2406.04566v1](https://arxiv.org/html/2406.04566v1) | 原登记 2024-06-10T01:38:45Z · 标准完成 · AGENT-PLANNING |
| [New #103](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item103) | [2406.04584v1](https://arxiv.org/html/2406.04584v1) | 原登记 2024-06-10T01:39:10Z · 标准完成 · TRAIN-DATA |
| [New #105](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item105) | [2406.04594v1](https://arxiv.org/html/2406.04594v1) | 原登记 2024-06-10T01:39:24Z · 深入完成 · TRAIN-DISTRIBUTED-TRAINING |
| [New #113](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item113) | [2406.04606v1](https://arxiv.org/html/2406.04606v1) | 原登记 2024-06-10T01:39:41Z · 标准完成 · TRAIN-DATA |
| [New #121](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item121) | [2406.04619v1](https://arxiv.org/html/2406.04619v1) | 原登记 2024-06-10T01:39:58Z · 标准完成 · MULTIMODAL-GENERATIVE-PARADIGMS |
| [New #132](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item132) | [2406.04638v1](https://arxiv.org/html/2406.04638v1) | 原登记 2024-06-10T01:40:26Z · 标准完成 · TRAIN-DATA |
| [New #134](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item134) | [2406.04640v1](https://arxiv.org/html/2406.04640v1) | 原登记 2024-06-10T01:40:29Z · 标准完成 · AGENT-RAG |
| [New #142](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item142) | [2406.04659v1](https://arxiv.org/html/2406.04659v1) | 原登记 2024-06-10T01:40:57Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #147](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item147) | [2406.04670v1](https://arxiv.org/html/2406.04670v1) | 原登记 2024-06-10T01:41:12Z · 深入完成 · AGENT-RAG |
| [New #149](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item149) | [2406.04673v1](https://arxiv.org/html/2406.04673v1) | 原登记 2024-06-10T01:41:16Z · 深入完成 · MULTIMODAL-GENERATIVE-PARADIGMS |
| [New #157](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item157) | [2406.04692v1](https://arxiv.org/html/2406.04692v1) | 原登记 2024-06-10T01:41:43Z · 深入完成 · AGENT-MULTI-AGENT |
| [New #158](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item158) | [2406.04693v1](https://arxiv.org/html/2406.04693v1) | 原登记 2024-06-10T01:41:44Z · 深入完成 · TRAIN-PRETRAINING |
| [New #168](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item168) | [2406.04712v1](https://arxiv.org/html/2406.04712v1) | 原登记 2024-06-10T01:42:11Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #190](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item190) | [2406.04756v1](https://arxiv.org/html/2406.04756v1) | 原登记 2024-06-10T01:43:13Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #197](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item197) | [2406.04772v1](https://arxiv.org/html/2406.04772v1) | 原登记 2024-06-10T01:43:36Z · 标准完成 · TRAIN-PRETRAINING |
| [New #210](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item210) | [2406.04800v1](https://arxiv.org/html/2406.04800v1) | 原登记 2024-06-10T01:44:15Z · 标准完成 · WORLDVIEW-LLM-INTELLIGENCE |
| [New #211](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item211) | [2406.04801v1](https://arxiv.org/html/2406.04801v1) | 原登记 2024-06-10T01:44:16Z · 标准完成 · MODEL-MOE |
| [New #214](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item214) | [2406.04806v1](https://arxiv.org/html/2406.04806v1) | 原登记 2024-06-10T01:44:23Z · 深入完成 · MULTIMODAL-EMBODIED-VLA |
| [New #218](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item218) | [2406.04814v1](https://arxiv.org/html/2406.04814v1) | 原登记 2024-06-10T01:44:34Z · 标准完成 · TRAIN-DATA |
| [New #235](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item235) | [2406.04836v1](https://arxiv.org/html/2406.04836v1) | 原登记 2024-06-10T01:45:04Z · 标准完成 · TRAIN-SFT |
| [New #242](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item242) | [2406.04845v1](https://arxiv.org/html/2406.04845v1) | 原登记 2024-06-10T01:45:17Z · 标准完成 · TRAIN-DISTRIBUTED-TRAINING |
| [New #243](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item243) | [2406.04847v1](https://arxiv.org/html/2406.04847v1) | 原登记 2024-06-10T01:45:20Z · 标准完成 · WORLDVIEW-LLM-INTELLIGENCE |
| [New #244](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item244) | [2406.04848v1](https://arxiv.org/html/2406.04848v1) | 原登记 2024-06-10T01:45:21Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #247](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item247) | [2406.04854v1](https://arxiv.org/html/2406.04854v1) | 原登记 2024-06-10T01:45:30Z · 标准完成 · TRAIN-SFT |
| [New #257](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item257) | [2406.04872v1](https://arxiv.org/html/2406.04872v1) | 原登记 2024-06-10T01:45:56Z · 标准完成 · TRAIN-DATA |
| [New #258](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item258) | [2406.04873v1](https://arxiv.org/html/2406.04873v1) | 原登记 2024-06-10T01:45:57Z · 标准完成 · MULTIMODAL-GENERATIVE-PARADIGMS |
| [New #274](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item274) | [2406.04906v1](https://arxiv.org/html/2406.04906v1) | 原登记 2024-06-10T01:46:45Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #285](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item285) | [2406.04930v1](https://arxiv.org/html/2406.04930v1) | 原登记 2024-06-10T01:47:18Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #290](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item290) | [2406.04938v1](https://arxiv.org/html/2406.04938v1) | 原登记 2024-06-10T01:47:30Z · 标准完成 · TRAIN-DISTRIBUTED-TRAINING |
| [New #313](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item313) | [2406.04989v1](https://arxiv.org/html/2406.04989v1) | 原登记 2024-06-10T01:48:40Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #331](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item331) | [2406.05038v1](https://arxiv.org/html/2406.05038v1) | 原登记 2024-06-10T01:49:48Z · 标准完成 · MULTIMODAL-GENERATIVE-PARADIGMS |
| [New #336](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item336) | [2406.05053v1](https://arxiv.org/html/2406.05053v1) | 原登记 2024-06-10T01:50:10Z · 标准完成 · PLATFORM-EVALUATION-SYSTEM |
| [New #341](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item341) | [2406.05064v1](https://arxiv.org/html/2406.05064v1) | 原登记 2024-06-10T01:50:25Z · 深入完成 · AGENT-PLANNING |
| [New #347](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item347) | [2406.05075v1](https://arxiv.org/html/2406.05075v1) | 原登记 2024-06-10T01:50:40Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #352](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item352) | [2406.05082v1](https://arxiv.org/html/2406.05082v1) | 原登记 2024-06-10T01:50:50Z · 标准完成 · MULTIMODAL-GENERATIVE-PARADIGMS |
| [New #354](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item354) | [2406.05085v1](https://arxiv.org/html/2406.05085v1) | 原登记 2024-06-10T01:50:54Z · 标准完成 · AGENT-RAG |
| [New #360](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item360) | [2406.05109v1](https://arxiv.org/html/2406.05109v1) | 原登记 2024-06-10T01:51:27Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #366](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item366) | [2406.05127v1](https://arxiv.org/html/2406.05127v1) | 原登记 2024-06-10T01:51:52Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [New #368](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item368) | [2406.05130v1](https://arxiv.org/html/2406.05130v1) | 原登记 2024-06-10T01:51:56Z · 标准完成 · TRAIN-LORA |
| [Cross #380](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item380) | [2406.04432v1](https://arxiv.org/html/2406.04432v1) | 原登记 2024-06-10T01:35:39Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [Cross #384](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item384) | [2406.04527v1](https://arxiv.org/html/2406.04527v1) | 原登记 2024-06-10T01:37:51Z · 标准完成 · MULTIMODAL-GENERATIVE-PARADIGMS |
| [Cross #386](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item386) | [2406.04592v1](https://arxiv.org/html/2406.04592v1) | 原登记 2024-06-10T01:39:21Z · 标准完成 · TRAIN-PRETRAINING |
| [Cross #387](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item387) | [2406.04615v1](https://arxiv.org/html/2406.04615v1) | 原登记 2024-06-10T01:39:53Z · 标准完成 · MULTIMODAL-REPRESENTATION |
| [Replacement #441](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item441) | [2302.12246v4](https://arxiv.org/html/2302.12246v4) | 当期精确 v4 · 深入完成 · AGENT-CONTEXT |
| [Replacement #447](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item447) | [2306.00344v2](https://arxiv.org/html/2306.00344v2) | 当期精确 v2 · 深入完成 · WORLDVIEW-WHY-MODELS-LEARN |
| [Replacement #451](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item451) | [2306.08889v3](https://arxiv.org/html/2306.08889v3) | 当期精确 v3 · 深入完成 · MULTIMODAL-REPRESENTATION |
| [Replacement #452](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item452) | [2306.11825v2](https://arxiv.org/html/2306.11825v2) | 当期精确 v2 · 深入完成 · MODEL-SAMPLING |
| [Replacement #471](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item471) | [2310.04799v3](https://arxiv.org/html/2310.04799v3) | 当期精确 v3 · 深入完成 · TRAIN-LORA |
| [Replacement #479](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item479) | [2310.15123v2](https://arxiv.org/html/2310.15123v2) | 当期精确 v2 · 深入完成 · AGENT-WORKFLOW |
| [Replacement #489](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item489) | [2311.08588v3](https://arxiv.org/html/2311.08588v3) | 当期精确 v3 · 深入完成 · PLATFORM-EVALUATION-SYSTEM |
| [Replacement #492](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item492) | [2311.09766v4](https://arxiv.org/html/2311.09766v4) | 当期精确 v4 · 深入完成 · PLATFORM-EVALUATION-SYSTEM |
| [Replacement #495](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item495) | [2311.17438v4](https://arxiv.org/html/2311.17438v4) | 当期精确 v4 · 深入完成 · AGENT-PLANNING |
| [Replacement #517](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item517) | [2401.06766v3](https://arxiv.org/html/2401.06766v3) | 当期精确 v3 · 深入完成 · AGENT-CONTEXT |
| [Replacement #523](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item523) | [2401.13919v4](https://arxiv.org/html/2401.13919v4) | 当期精确 v4 · 深入完成 · AGENT-WORKFLOW |
| [Replacement #552](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item552) | [2402.10671v2](https://arxiv.org/html/2402.10671v2) | 当期精确 v2 · 深入完成 · AGENT-RAG |
| [Replacement #557](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item557) | [2402.11655v2](https://arxiv.org/html/2402.11655v2) | 当期精确 v2 · 深入完成 · WORLDVIEW-REPRESENTATION |
| [Replacement #561](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item561) | [2402.12071v2](https://arxiv.org/html/2402.12071v2) | 当期精确 v2 · 深入完成 · PLATFORM-EVALUATION-SYSTEM |
| [Replacement #568](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item568) | [2402.14865v2](https://arxiv.org/html/2402.14865v2) | 当期精确 v2 · 深入完成 · PLATFORM-EVALUATION-SYSTEM |
| [Replacement #582](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item582) | [2403.04696v2](https://arxiv.org/html/2403.04696v2) | 当期精确 v2 · 深入完成 · PLATFORM-EVALUATION-SYSTEM |
| [Replacement #586](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item586) | [2403.07750v2](https://arxiv.org/html/2403.07750v2) | 当期精确 v2 · 深入完成 · TRAIN-DATA |
| [Replacement #608](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item608) | [2404.15247v2](https://arxiv.org/html/2404.15247v2) | 当期精确 v2 · 深入完成 · TRAIN-LORA |
| [Replacement #719](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item719) | [2403.13748v2](https://arxiv.org/html/2403.13748v2) | 当期精确 v2 · 深入完成 · WORLDVIEW-WHY-MODELS-LEARN |
| [Replacement #720](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item720) | [2404.04947v2](https://arxiv.org/html/2404.04947v2) | 当期精确 v2 · 深入完成 · MULTIMODAL-REPRESENTATION |

## 复核补证

- [New #72](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item72) 的[原稿 2406.04520v1](https://arxiv.org/html/2406.04520v1)返回精确正文。经定位实证和成立边界补收，标准完成。
- [New #140](https://web.archive.org/web/20240610031200id_/https://arxiv.org/list/cs/new#item140) 的[原稿 2406.04657v1](https://arxiv.org/html/2406.04657v1)返回精确正文。经定位实证和成立边界补收，深入完成。
