# 2024-10-27 Daily 出处与定点检查

目标日为北京时间 2024-10-26，即 UTC `[2024-10-25T16:00:00Z, 2024-10-26T16:00:00Z)`。以下证据保存目录停止位置、主线与包版本差别。文章日期、代码对象或申请出现、正式合入和安装工件角色不相互代替。[回正本](../../27/README.md)

## arXiv 窗口与日期污染

按 [官方历史日程](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)，周四 EDT 20:00 的 Friday 公告早于目标日，周五、六没有例行公告。独立查 [cs/new CDX 10-24..29](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20241024&to=20241029&output=json&filter=statuscode%3A200)，587 条中 81 个 UTC 10-26 记录均登记同一 digest `6CVR7JNKNFY2PRZEDMTCOOJYG4HZH4VO`。实际打开 [10-25T17:03:06Z](https://web.archive.org/web/20241025170306id_/https://arxiv.org/list/cs/new)、[10-26T03:01:50Z](https://web.archive.org/web/20241026030150id_/https://arxiv.org/list/cs/new) 及刚越过右端的 [10-26T16:50:38Z](https://web.archive.org/web/20241026165038id_/https://arxiv.org/list/cs/new)。三份解压字节一致，2,191,277 B，SHA256 `e180b7fa0e3f7b2ac38e483e2be6fbc9dad87cfe6c659fd522dfd939ecf46894`。内页均为 Friday, 25 October 2024，411 New、52 Cross、279 Replacement，共 742 个旧位置。周末重放不重收。核心分类 `cs.AI/CL/LG/CV/DC/RO`、`stat.ML` 具日 CDX 为空，与母榜/补检的实际角色并存，未使用 Catchup。

[DataCite arXiv 首次登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-25T16%3A00%3A00Z+TO+2024-10-26T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&sort=name) 页 1、2、3 均空。官方 OAI arXivRaw `set=cs` 对 [10-25](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-25&until=2024-10-25&set=cs) 回 426 个 datestamp 实体、无续页，[10-26](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-26&until=2024-10-26&set=cs) 回 `noRecordsMatch`。日级 OAI 不推出本日正式论文变化。另按两 UTC 日及 25 日 16–23 小时、26 日 00/01 小时检索 DataCite 原 `dates`。10-25／26 的日标命中 1301／1271 个 DOI，25 日小时组各 58、82、62、38、37、33、23、17，26 日早两组 28、17；每组检查到空页。只筛 `dateType=Updated` 同时真落窗口的精确记录，实有以下七件。不能拿搜索 token 命中当原出版事件。

| 定点时间 UTC | 精确身份 | 处置 |
| --- | --- | --- |
| 10-25T16:10:48Z | [2410.09404v1](https://arxiv.org/abs/2410.09404v1) | 早在 10-15 注册的网格无关积分数值方法，主题不适用，非新大模型材料。 |
| 10-25T16:32:30Z | [2406.12279v2](https://arxiv.org/abs/2406.12279v2) | 机制设计／经济学论，v2 7 月已提交，无日期上适用的新模型或系统方法。 |
| 10-25T18:51:43Z | [1705.08439v4](https://arxiv.org/abs/1705.08439v4) | v4 提交 2017-12-03，当窗 PDF `Last-Modified=10-25T23:48:41Z`，原件与正式版本的 PDF 大小不同，两个正文的核心方法和受测 Hex 早在 [NeurIPS 2017 正式论文](https://proceedings.neurips.cc/paper_files/paper/2017/hash/d8e1344e27a5b08cdfd5d027d9b8d6de-Abstract.html)／[作者 2017 博客](https://davidbarber.github.io/blog/2017/11/07/Learning-From-Scratch-by-Thinking-Fast-and-Slow-with-Deep-Learning-and-Tree-Search/)。无新版本或本窗公告。 |
| 10-25T18:56:07Z | [2410.15386v1](https://arxiv.org/abs/2410.15386v1) | 首次注册 10-22，Isabelle 的 DP 形式化框架含原版本证据，未在本日新增精确版本，无本窗模型或实际防护变化。 |
| 10-25T20:04:31Z／20:05:20Z／20:05:57Z | [2410.12512v2](https://arxiv.org/abs/2410.12512v2)、[2311.14181v1](https://arxiv.org/abs/2311.14181v1)、[2304.11412v1](https://arxiv.org/abs/2304.11412v1) | 代数几何，全部范围外。仅用标题、分类与精确旧版本日期作日期控制。 |

## Meta 精确工件与主线

| 工件 | 上传 UTC | publisher wheel SHA256 |
| --- | --- | --- |
| [llama-models .45](https://pypi.org/pypi/llama-models/0.0.45/json) | 10-24T19:14:35.924387Z | `0e02c35b5c162ddde3b9e79a558db4cf90dc751ea25710a6c8a6a70f6315df4b` |
| [llama-models .46](https://pypi.org/pypi/llama-models/0.0.46/json) | 10-25T20:11:12.311155Z | `05c4ec10fe8a5ed7a654a9c4b64fea515cd192a9672f0927b4acc178144cb53d` |
| [llama-stack .45](https://pypi.org/pypi/llama-stack/0.0.45/json) | 10-24T19:14:39.940807Z | `eb4b66ed06eb78506127d54ea476d8fb439f149443e95c9ccb0d17baa843fe1e` |
| [llama-stack .46](https://pypi.org/pypi/llama-stack/0.0.46/json) | 10-25T20:11:15.581393Z | `f29202acf085a29b29987245fe3a6a1a641b73e5ab85a6afdc607b7706ba6c81` |

四个实际 wheel 的 SHA256 与包元数据逐个相同。忽略 `.dist-info` 和目录条目后，Models `.45→.46` 47→47，仅 `llama_models/llama3/api/args.py` 变化。模型参数带 `scheme` enum 和 `spinquant` bool，量化路径消费同 checkpoint 格式。Stack 259→283，24 文件新增、0 删除、32 路径原地字节变更。包内有 11 个 `templates/*/build.yaml`、`hadamard_utils.py` 及元参考的 scoring/settings/tests。没有 `providers/impls/meta_reference/eval/`。不安装任何依赖或模型，工件实证只到打包和代码路径。

| 精确公开 PR 身份 | 初开／合流 UTC | 本次核验边界 |
| --- | --- | --- |
| [#327](https://github.com/ogx-ai/ogx/pull/327) · [固定 patch](https://github.com/ogx-ai/ogx/commit/07f9bf723fdf3ae054af959df7d776f8b1653b97.patch) | 10-25T19:13:23Z／19:51:22Z | `--list-templates` 的找路径依赖发行包内文件；11 个目标清单见 wheel，服务运行和凭据不由列举证明。 |
| [#326](https://github.com/ogx-ai/ogx/pull/326) · [固定 patch](https://github.com/ogx-ai/ogx/commit/c05fbf14b33289edae5fddd142f4bc3dea1d8b64.patch) | 10-25T18:49:43Z／19:58:49Z | 只支持这条 `int4_weight_int8_dynamic_activation` loader scheme，严格 load 后按 `spinquant` 处理目标 `w2`，Hadamard 分组的维度必须匹配且适用二次幂。对照 '.45' 的模型卡／权重与本日包源码角色不同，受限模型不重试。 |
| [#303](https://github.com/ogx-ai/ogx/pull/303) · [固定 patch](https://github.com/ogx-ai/ogx/commit/abdf7cddf3a61d9bccf2cfba3d0c50862be906b3.patch) | 10-24T18:40:12Z／10-25T20:12:39Z | 早 PR 首开在上一 BJT 日。本次具名合入将输入 schema、普通生成、评分、进程内结果分开。`evaluate_batch` 同次等待批量执行后才以本地 ID 写结果，与无阻塞分布式作业不同。取消未实现、缺不可信输入的通用安全保证，仅纳具名受控原型。 |
| [#324](https://github.com/ogx-ai/ogx/pull/324) · [固定 patch](https://github.com/ogx-ai/ogx/commit/7ec79f3b9d727ed0a3673c97996213737ffaf1af.patch) | 10-25T17:45:41Z／21:21:12Z | 具名 Together adapter 的普通 completion，双方分开请求与结果角色，不把定义和后到 merge 写成所有 provider 的通用兼容。 |
| [#329](https://github.com/ogx-ai/ogx/pull/329) · [固定 patch](https://github.com/ogx-ai/ogx/commit/9b85d9a8417d059eb668a0ce4a2df38777c30570.patch) | 10-25T22:43:11Z／23:12:11Z | Fireworks 单项的 completion 形状、 stream 与本地测试覆盖，去除固定 chunk 数假设只表示接口测试宽了，非时延对照。 |

`#296 scoring schema`、`#295 TGI 普通 completion` 与 `#300 session turns` 在上日主线已具名，不重复把这些作为 on-disk `.46` 的重新发明。上下游从 `#287`／`#288` 到评分和实际评测 provider 的版本关系继续保持；本窗之后的 sdist、`.47` 边界不回填。Ch49 `量化前先诊断分布` 说明同一张量变换、实际权重配套和数值验收，Ch66 `评价系统` 保生成和评分各自角色。本日是具体软件发布边界，未改书。

## 其他机构实际停点

- OpenAI [研究及新闻 RSS](https://openai.com/news/rss.xml) 日界最近 10-23 sCM → 10-29 企业客服，10-30 SimpleQA 再后。API 日志 10-17 → 10-30，PyPI [1.52.2](https://pypi.org/pypi/openai/1.52.2/json) 上传 10-23T23:05:28.470489Z 已在 BJT 10-24。本日目录历史专页缺。
- Anthropic Research、News 和 API 当前可见 10-22 原产品与 0.37.1，包版本在 10-22T19:15Z 后邻非目标日。目标日附近 [Research CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com/research&from=20241024&to=20241027&output=json&filter=statuscode:200) 无可用当日目录；保既有桌面 beta 与托管日期角色。
- Google Research、DeepMind publications/blog 及 Vertex/Gemini 日志均用具名入口。Vertex 生成更新按 10-22→29，本日缺旧 Gemini 段。独立的 [Vertex AI Search 更新](https://cloud.google.com/generative-ai-app-builder/docs/release-notes) 显示 10-25 date-only；公布时区没有建立，先前老/新官方域对应原档均没有当期可读证据。具体 grounding 口径只有同日原 Announcement 或明确作者日期才重开。保持已知挑战停止。
- Z.ai Research 前两页和 09-10→10-28 新闻段、CogVideo/GLM-4 两工程入口都在历史注册。其 25..26 两个 `commitGroups=[]`，分别 `created` 和 `merged` 的 4 组 `openCount=0, closedCount=0`。Qwen VL、DeepSeek Janus、ERNIE 默认 release/v1.5 同范围的入口也为空。从可读截面推不出整个研究目录当年无内容。
- Seed 论文 19/18/10 分三段，共 47 份，官方总 52；博客 2/0/0，总标 31。具名论文邻日经 `PublishDate` 对读，不用 API 的 `total` 代未显示记录。MiniMax zh p9 日期 10-23→30、en p9 末到 2025-02-09，p10 no more，保域和时代边界。Kimi changelog 09-30→11-04 本窗未见可采用事项，MiMo 源不适用。腾讯混元完整暂停未访问。
- Runway 只核原 [Act-One 作者定义](https://runway.com/research/introducing-act-one)和 [渐进服务日志](https://runwayml.com/changelog)。原博客于 BJT 10-23，后者 10-25 day-only，工具的正式逐步交付和研究当日公开不同。本窗没有新的比较或技术构件，不用当前上线状态倒推。
