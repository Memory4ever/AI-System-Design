# 2023-09-21 Daily：来源与作者侧交接

2026-12-16T11:03:34+08:00；本窗为 2023-09-20 北京时间。没有更改 Books、状态或索引。

UTC [2023-09-19T16:00Z, 2023-09-20T16:00Z)。按日复读入口。

## 原件与时间

- 同期榜：Wayback Availability 对 09-19 12Z 的 cs/new 仍指 09-16 12:09:22Z，标题 Fri 15 Sep；非目标分栏。Atom `submittedDate:[202309181800 TO 202309191800]`；cat=cs.CL/LG/AI/DC/CV/AR/PL/IR/RO，ti=transformer/diffusion/inference/retrieval/multimodal/agent/training，all=language model。从 0、上限 150，实际 89/89。晚公开的较早提交和旧稿修订不在等价范围。
- 逐 DOI JSON：client arxiv.content、state findable、publisher arXiv，按 [官方公告规则](https://info.arxiv.org/help/availability.html)复算最早界同为 09-20 00:00Z。只核公告日，不用 Atom 日期、DataCite created 或晚版全文冒充。

| ID / DOI | v1 提交 UTC | registered UTC |
| --- | --- | --- |
| [10150](https://api.datacite.org/dois/10.48550/arXiv.2309.10150) | 09-18 21:00:38Z | 09-20 01:03:45.000Z |
| [10285](https://api.datacite.org/dois/10.48550/arXiv.2309.10285) | 09-19 03:20:02Z | 09-20 01:06:51.000Z |
| [10305](https://api.datacite.org/dois/10.48550/arXiv.2309.10305) | 09-19 04:13:22Z | 09-20 01:07:19.000Z |
| [10400](https://api.datacite.org/dois/10.48550/arXiv.2309.10400) | 09-19 08:03:38Z | 09-20 01:09:34.000Z |
| [10668](https://api.datacite.org/dois/10.48550/arXiv.2309.10668) | 09-19 14:50:38Z | 09-20 01:15:53.000Z |
| [10677](https://api.datacite.org/dois/10.48550/arXiv.2309.10677) | 09-19 15:02:58Z | 09-20 01:16:05.000Z |
| [10691](https://api.datacite.org/dois/10.48550/arXiv.2309.10691) | 09-19 15:25:42Z | 09-20 01:16:25.000Z |
| [10818](https://api.datacite.org/dois/10.48550/arXiv.2309.10818) | 09-19 17:59:54Z | 09-20 01:19:23.000Z |

## 具名早稿与排除

- OpenAI RSS 第 1,470 条的切片无本日目标条目。另实取[作者帖的同期嵌入](https://community.openai.com/t/dall-e-3-announcement-coming-soon/385170)，ID `1704545442749628695` 的原件为 [OpenAI 预告](https://twitter.com/OpenAI/status/1704545442749628695)，嵌入 17:17/实际发帖 ID 时钟约 17:17 UTC，换 BJT 为次日，不把 UTC 日标签当本日报道或 GA。
- [百川 2 v1](https://arxiv.org/html/2309.10305v1)和[发布制品](https://github.com/baichuan-inc/Baichuan2)同族。实际取到 [09-18 04:49:32Z 厂商 CDN 回放](https://web.archive.org/web/20230918044932id_/https://cdn.baichuan-ai.com/paper/Baichuan2-technical-report.pdf)，SHA256 `36f1adbbfda819861bfe24ecf4c9a2095d80db7e3b3ce2a1de259131b5f42180`；和 [arXiv v1 PDF](https://arxiv.org/pdf/2309.10305v1) 均 28 页。两版抽取对照：训练数据去重、NormHead、Max-z、尺度拟合与附录 NormHead 验证两版已有；版式、作者和引用位置有变化，已核命题无首次正文增量。[09-20 07:20:55Z 的 README 提交](https://github.com/baichuan-inc/Baichuan2/commit/6ac2efda163a)把已发布的 CDN 技术报告换成 arXiv 链接。不将换链或权重归入本窗 §3，也不声称 09-18 是首次发布的确切日。
- [Q-Transformer v1](https://arxiv.org/html/2309.10150v1) 已核动作分解、实机与模拟条件；作者 v1 所列带连字符的项目路由请求 404。两个项目路径及更早仓库时钟的后续回查见下节，不改变 v1 日期。[SlimPajama-DC v1](https://arxiv.org/html/2309.10818v1)是旧 SlimPajama 语料上的六配置同 token 对照，只取新增数据配比证据，不将旧语料发布重报。
- CFGPT 只作金融领域助手，RadOnc-GPT 是领域模型，不从域基准推广训练机制；具名安全命中仅看防御采用判断，跳过漏洞、越权或提取过程。次日报告不因此继承本日报告的来源或判断。

## 日源补证与校准边界

- UTC 半开窗 `[09-19T16:00Z,09-20T16:00Z)` 上实读 Qwen main、Qwen-VL master、Moonshot 官网 master、ChatGLM2 main、ERNIE release/v1.5，五个均为空 `commitGroups` 且无续页。HF 的 Qwen-7B/Chat 与 Qwen-VL/Chat 提交切片分别 30/36/33/50 条，口径是实际返回页，均无窗内记录；两文本仓的可见历史最早 09-24，不能外推同期全部制品。
- Seed 2023 论文切片 11/11、无后页、临近官方日期 09-09/10-20。CDX 精确路径限定 `20230920` 到 `20230921`、statuscode=200：DeepSeek、Kimi、智谱 Research、Seed Research、ERNIE Blog、MiniMax 英文 Blog、Google Research Publications 均返回空。本日 CS 总榜与 CL/LG/AI/CV/DC 各类同窗精确 CDX 为空（AI/CV/DC 首轮 TLS 失败后重试实得空）。
- Q-Transformer：v1 摘要的 [q-transformer.github.io](https://q-transformer.github.io/) 与 v2 列出的 [qtransformer.github.io](https://qtransformer.github.io/) 不同；后者现可读且同家族。[现存 Pages 仓库元数据](https://api.github.com/repos/qtransformer/qtransformer.github.io)显示 `created_at=2023-10-17T00:15:11Z`、`pushed_at=2023-10-17T07:03:09Z`；它包含 [09-06 22:52:42Z 的继承提交](https://github.com/qtransformer/qtransformer.github.io/commit/e82ee5870097ec56d40120d8e01ee7e79cd688de)，该提交树已含 `assets/q-transformer.pdf`，但提交时钟不能证明那个 PDF 当时可公开读取，现有仓库创建时间也不能证明更早的其它仓库不存在。此前 CDX 无成功的窗前回放；[PMLR 确版](https://proceedings.mlr.press/v229/chebotar23a.html)卷标 11 月，[OpenReview v1 API](https://api.openreview.net/notes?id=0I3su3mkuL)及 [v2 API](https://api2.openreview.net/notes?id=0I3su3mkuL)本轮只返回访问挑战，没有可用公开时间。保留当窗 arXiv v1，不另计项目，不证明全球首公开；只有带早期公开时点、可核正文的回放或作者发布才重开。
- 原稿百川证据重算已有旧 PDF SHA-256 与上文一致；09-20 README 提交只改 README。原稿具名技术差额不重计，不因后版附录字母改变而改判。

## 定点来源增量

2026-12-16 15:09 +08；独立复核仍待，以下是作者侧记录。

- [HF 09-20 推荐页](https://huggingface.co/papers?date=2023-09-20)一页到 Previous/Next 导航，六条实际处理：10668、10150、10818 已在表中；10706 OpenBA 与 10537 FoleyGen 拟收；10279 POP3D 看过[v1](https://arxiv.org/abs/2309.10279v1)摘要和 §§3/5.1，空间雕刻约束扩画掩码，每对象自优化且补全视图是伪标签；未新增可转用的基础模型训练、时序状态或交互机制，不把单物体重建当世界模型，按范围排除。已有正式贡献即不因推荐重复计数。
- [DataCite 注册窗页](https://api.datacite.org/dois?prefix=10.48550&query=registered%3A%5B2023-09-19T16%3A00%3A00Z%20TO%202023-09-20T16%3A00%3A00Z%7D&page%5Bsize%5D=1000)：arXiv prefix `10.48550`，BJT 当窗的 UTC 半开区间，1 页 839/839 个唯一 DOI。按登记分类字段只提取先前未单列的 `cs.OS/cs.PF/cs.MA` 与由 FoleyGen 触发的 `cs.MM`，合并 17 个标题；不把 839 条转成待逐项审阅的队列。原站 [cs.DC 九月月表首页](https://arxiv.org/list/cs.DC/2023-09?skip=0&show=100)给 100/217 的月目录切片而不是 Wed 20 Sep 三栏；SciRate 日查询仅返回访问挑战，均不补足原榜。
- 17 项筛选：10537 与上面同族；10724、10740、10787 是三条可分离的视觉定位、条件蒸馏、融合评价证据，表内待独立核。读题摘后排除：[10361](https://arxiv.org/abs/2309.10361v1)是 CLIP 自产标签配线性头的既有自训练做法、未见独立的新失效边界；[10738v1](https://arxiv.org/html/2309.10738v1)用音高/节奏词表给符号旋律设计掩码及长跨度填空，仅证该领域目标，v2 提交不另作公开或实质修订归属；[10765](https://arxiv.org/abs/2309.10765)是视频+DCT 的组内肢体行为分类；[10667](https://arxiv.org/abs/2309.10667)是地理声景检索的三路编码和对比对齐，未给可转用的配对约束；[10075](https://arxiv.org/abs/2309.10075v1)比较 OPS/OP2 带宽负载的 SYCL 跨设备移植，不是模型算子/执行计划的对照；[10281](https://arxiv.org/abs/2309.10281)以 MySQL/RocksDB CPU 仿真拟合代理，无模型系统负载。其余 7 项按标题限定：10275、10657、10007（传统导航/控制，不是模型 Agent）；10729、10487、10166、10132（金融仿真、设备取证、5G、制造控制）；不读安全命中的操作细节。
- Meta 的 [FoleyGen 作者项目页](https://xinhaomei.github.io/foleygen_demo/)和 v1 首页明确联署 Meta；不因 Meta 刊目第 24 页无日期行而遗漏，以同一 arXiv 家族入表，不从项目页倒推发布日期。百度 [ERNIE develop 日期窗](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-19T16%3A00%3A00Z&until=2023-09-20T16%3A00%3A00Z) REST 限流后原站页面实际返回 `commitGroups=[]` 和 `hasNextPage=false`，补足此分支切片；未恢复机构技术档。

### 新增具名 v1 日期

均以 arXiv v1 提交和 `arxiv.content/findable` 的 DOI 登记原字段合判；同上表名义公告下界为 09-20 00:00Z，整个区间在北京 09-20。不把推荐日、登记时刻或后版提交当首发时刻。

| v1 / DOI | v1 提交 UTC | registered UTC |
| --- | --- | --- |
| [OpenBA](https://arxiv.org/abs/2309.10706v1) / [10706](https://api.datacite.org/dois/10.48550/arXiv.2309.10706) | 09-19 15:46:40Z | 09-20 01:16:45Z |
| [FoleyGen](https://arxiv.org/abs/2309.10537) / [10537](https://api.datacite.org/dois/10.48550/arXiv.2309.10537) | 09-19 11:33:43Z | 09-20 01:12:47Z |
| [Sound Source Localization](https://arxiv.org/abs/2309.10724v1) / [10724](https://api.datacite.org/dois/10.48550/arXiv.2309.10724) | 09-19 16:04:50Z | 09-20 01:17:11Z |
| [ConsistencyTTA](https://arxiv.org/abs/2309.10740v1) / [10740](https://api.datacite.org/dois/10.48550/arXiv.2309.10740) | 09-19 16:36:33Z | 09-20 01:17:34Z |
| [AV-SUPERB](https://arxiv.org/abs/2309.10787v1) / [10787](https://api.datacite.org/dois/10.48550/arXiv.2309.10787) | 09-19 17:35:16Z | 09-20 01:18:40Z |
