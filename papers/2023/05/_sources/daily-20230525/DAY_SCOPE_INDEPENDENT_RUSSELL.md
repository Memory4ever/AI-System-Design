# 05-25 独立范围、来源停止及代表性排除

复核者：Russell，非 05-25 作者。结论：本票所列原榜、来源停点及排除口径通过，供主协调和 Lovelace 合并；不代已分配的其余 New、修订、Books 或整日 §6。没有改日报、候选日期或共享文件。

## 双原榜与停止范围

- 独立读取实际 [01:02:26Z](https://web.archive.org/web/20230524010226id_/https://arxiv.org/list/cs/new) 和 [15:47:09Z](https://web.archive.org/web/20230524154709id_/http://arxiv.org/list/cs/new) 两份原实体。正文三栏都标 Wed 24 May，New 1–538、Cross 539–597、Replace 598–847；分别解析均为 538／59／250，847 个唯一 ID，顺序逐项相同，页脚实见 1–847/847、每页上限 2000。文件分别 1,715,189 与 1,715,249 字节，两份不同的 SHA-256 各自与 [Discovery](DISCOVERY.md#arxiv-原榜及边界)一致。北京源窗为 05-24，即 UTC `[2023-05-23T16:00:00Z, 2023-05-24T16:00:00Z)`，公告 dateline 独立于捕获时点。
- 重读 DataCite 缓存的日期、查询、分页与唯一 ID：4 页、1,036 个，条件为 `client.id:arxiv.content` 和上述注册日期区间。只作发现／身份补证，不作为逐项公开日期或扩大该榜的依据。按 CL/LG/AI 的模型与训练，DC/AR/PL/OS/PF 的执行与成本，CV/RO 的基础视觉和普通具身，以及 IR/MA 的证据与协作收束。本文只核下面的具名条目和来源端点，不把三栏、单个登记命中或已分工的题摘拉回全文队列。

## 指定 New 与原榜范围外样本

| 原榜与核查原件 | 独立处置 |
| --- | --- |
| #27 [Attention Dynamic Memory v1](https://arxiv.org/pdf/2305.13417v1#page=3) | 确认保排。实读 §2.3、§3 Eq.(3)、§5.1–5.3、Limitations：以词表投影后的 top-k 词交集度量两向量；英文 GPT/CounterFact，作者未用人类语义标注，同义但词面不同亦会降低交集。§5.1/Fig.6 有与既有 IOI 的对应，§5.2/Fig.7 有随机向量对照和 LN 前后读数，不能写成没有比较；但投影、近似和剪边限制使它不足以取代实证干预，也不能将低激活或未显示节点认作无作用。排除的是把可视化提升为新语义识别机制，不是否定诊断价值。 |
| #62 [Multimodal Automated Fact-Checking v1](https://arxiv.org/pdf/2305.13507v1#page=2) | 确认保排。原榜全题摘与 PDF Fig.2、§§2–3、§5 对读：声明检测／抽取、找证据、判定／解释是综述组织框架。Table 1 实有作者手标 ClaimReview 样本的非文本模态分布（合计 28.68%），不宜写成无作者数据；它不是受控的新模型、检索或证据核验比较。 |
| #269 [A Trip Towards Fairness v1](https://arxiv.org/pdf/2305.13862v1#page=5) | 确认限定排除。§3.2 是已有 LoRA 在反刻板配对语料上的适配；§4/Tables 3–4 有对照。Table 3 全域 OPT-2.7B 的 `ss` 66.75→64.26 同时 PPL 266.25→305.36；Table 4 的同一 LLaMA 前后 RTE 76.53→75.95、CoLA 66.15→69.23。反侧不能抹掉，也不能推出公平特性全面保持。数据、适配和评价人口没有拆成匹配的机制对照，不作另一种通用 LoRA／去偏方案。 |

原榜范围外样本实际读全题摘：#37 [遥感预训练评测 2305.13456](https://arxiv.org/abs/2305.13456v1) 的 resize/normalization 有受测有效性，限七个遥感数据集的迁移测量，不当通用模型改造；#258 [旅行记语料 2305.13844](https://arxiv.org/abs/2305.13844v1) 是日文地名提及、共指和链接标注资产，非新的模型／检索机制；#516 [VR 电竞调查 2305.14320](https://arxiv.org/abs/2305.14320v1) 是使用者人群和表现关联调查，非目标系统训练、推理或评估方案。此处只裁该日的适用范围，不判学科价值；未把其它已分配 New 重做一遍。

## 日期分支与有界保留

- **Google / DeepMind：** 实读 [目标窗 Google Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-23T16%3A00%3A00Z&published-max=2023-05-24T16%3A00%3A00Z&max-results=50) 唯一条目 *Resolving code review comments with ML*，`2023-05-23T10:51:00.007-07:00` = UTC 05-23 17:51:00.007 = 北京 05-24 01:51:00.007，事件归窗通过，技术证据复用原回执。后邻 [Google Pubs 实体](https://web.archive.org/web/20230526222836id_/https://research.google/pubs/) 的嵌入模板确指 `publications-9b0a415399d386eaca03d72b30f94733865268f1e39873e00a9373685b185739.json`；定点 CDX 原返回空，现址所得为 HTML 而非 JSON。DeepMind 的同窗目录缺口按 Discovery 原查询保留；博客不代这两个可定日研究目录。
- **Anthropic：** 两份现行原文 JSON-LD 皆 `datePublished=2023-05-24T00:00:00.000Z`、2026 更新，不能独立将当时首公开定到此窗。实读 [Circuits 18:08:09Z](https://web.archive.org/web/20230524180809id_/https://transformer-circuits.pub/2023/may-update/index.html) 和 [Dreams 19:30:11Z](https://web.archive.org/web/20230524193011id_/https://transformer-circuits.pub/2023/interpretability-dreams/index.html) 正文均写 May 24th 而无时区或时分，两次抓取到北京都已 05-25。Dreams 导言自述汇集旧构想，可按贡献关闭，不必靠日期排除；Circuits 确有标作初步的压力／几何和受限 toy 结果，日期仍待带时区同期原文、第一方发布或能把首次公开夹到本窗的证据。晚抓取也不证明一定窗外。
- **Meta / MMS：** [FAIR 06:05:53Z](https://web.archive.org/web/20230524060553id_/https://ai.facebook.com/research/) 本次重新实际取回，HTTP 200、Memento 时间吻合，gzip 48,903 字节，SHA-256 `b49e1255d92151ddb05b79516837bbd1f32e8c9a5d8fc02073ceb4e785fb0751`；解压后原 Research 页六篇精选无完整日期队列，Newsroom 实际空 JSON 只证那次请求。#67 [MMS 确版](https://arxiv.org/abs/2305.13516v1) 在本榜，精确 DOI 为 `arxiv.content/findable`、05-24 01:04:53Z；[现行作者论文页](https://ai.meta.com/research/publications/scaling-speech-technology-to-1000-languages/)标 May 22，上游 [作者文章](https://ai.meta.com/blog/multilingual-model-speech-recognition/)是另一公开表面。两份来源不证明所见当前 PDF 曾在该早日公开，旧仓 artifact 也不等论文首发。不另纳本窗、原事件日期不动；仅在取得同期具名正文／确版制品且支持独立技术差额时重开。
- **其余有界分支：** News RSS 重新按带时区筛 1,492 项，目标窗零，非 OpenAI 研究全集。Seed 官方年档重新请求论文／博客 × US/CN 四切片，HTTP 200、11/0/0/0、四组 `has_more=false`，按毫秒 `ArticleMeta.PublishDate` 定窗均零。ChatGLM 官方日期页可见 12:11:18／12:53:49／12:59:34／22:10:36 北京时刻；不重作已核许可／说明与社区链接，也不把 commit 当独立公开时刻、法律解释或执行证据。ERNIE 的 `commitGroups=[]` 局限在 develop 页。Qwen、DeepSeek、Kimi、MiniMax 对 Discovery 名列的官方入口的精确 CDX 空结果只保对应 URL 与窗口边界，不能写机构无发布；Hunyuan 未访问。对这些外部保留项只在获同期可读目录、明确具名发布或可断日原始事件后定点重开，不用于正面证据、Books 或无遗漏断言。
