# 2023-06-17 Daily：同期来源与首批交接

唯一窗口：北京 2023-06-16 00:00:00 至次日 00:00:00（不含），即 `2023-06-15T16:00:00Z` 至 `2023-06-16T16:00:00Z`（不含）。作者仅负责本日；不得从这里推断相邻日、Books 权限或独立验收。原始正文为[当日主稿](../../17/README.md)。

## arXiv 原榜与时间绑定

从 [原始 CS `/new` 的 CDX 索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230616&to=20230616&filter=statuscode%3A200&output=json&fl=timestamp,original,statuscode)进入原页面回放，仅以页面自己的 `announced` 判断版次。`20230616002149`、`20230616003000` 虽为窗口内抓取，页头仍为 Wed 14 Jun，排除；不是 06-16 的零结果或同版差异。目标页显示提交跨度 Tue 13 Jun 至 Thu 15 Jun，公告版 Fri 16 Jun。`20230616054251` / `20230616104411` / `20230616153725` 为三次同版抓取（分别北京 13:42:51 / 18:44:11 / 23:37:25，均非平台首发时分）。比较 1,089 个唯一榜号的三段 ID 及排序：New #1–612、Cross #613–695、Replace #696–1089；末页未分页，页上限 2,000。早晚仅见 #613 学科标签差异（早抓含 cs.MS，晚抓不含；主类及标题不变），未进项目主题。精确来源：[早抓](https://web.archive.org/web/20230616054251id_/https://arxiv.org/list/cs/new)、[中抓](https://web.archive.org/web/20230616104411id_/https://arxiv.org/list/cs/new)、[晚抓](https://web.archive.org/web/20230616153725id_/https://arxiv.org/list/cs/new)、[晚抓原始 HTML（gzip）](./ARXIV_CS_NEW_20230616153725.html.gz)。

New 候选用同版对应榜号绑定公告日期，精确 v1 作者稿绑定机制与证据。v1 submission header 是提交事件；不以它或抓取时间代替公开公告日期。Replace 需要独立绑定父子版及修订事件，不能类推取得。没有用 Catchup，也没有访问暂停腾讯。

计数抽检口径：对每段仅计记录 `<dt>` 中 `title="Abstract"` 的主链接，每个 `<dt>` 一次；不统计副链接或说明文字内的 `/abs/` 引用。按主协调在对话独核报告的对照，直接数一切 `/abs/` 链接会误得 625/85/397，共 1,107；不是第二种候选分母，不影响版次或 DOI 日期。

### 当前主题检查边界

第一道窄查是在同期 CS 原榜三段中用 `CL/LG/AI/CV/RO/DC/AR/PL/OS/PF/IR/MA` 学科标签与主题词交集提取线索：`language model, LLM, Transformer, diffusion, quantiz*, neural architecture, mixture of experts, accelerat*, offload, kernel fusion, instruction tuning, in-context, contrastive, pre-train, distill, world model, visual language, vision-language, multimodal, text-to-image, retrieval-augmented, multi-agent, speculative, serving`。明显范围外不进原件；通过这道词表的是 98 New / 7 Cross / 60 Replace 个线索，不是全量语义筛选或证据队列。其后做同义词、主分类校验、具名父子差异和原文比较，见下。禁止按榜号数追求逐篇关闭。

对十二类各尝试 CDX，查询参数与 CS 相同，仅将 `arxiv.org/list/cs/new` 改为 `arxiv.org/list/cs.<CLASS>/new`。`curl` 取 `CL/LG/AI/RO` 返回 HTTP 200、空数组；`CV/DC/AR/PL/OS/PF/IR/MA` 为 TLS 连接错误。以上不是历史上不存在公告。可执行替代是同版 CS 上的主/次标签与语义标题复扫、具名补检和公开事件回绑，不等待新抓取后才继续。

在同版 CS 上按主/次标签补试三条狭义标题交集：系统 `DC/AR/PL/OS/PF × GPU/RDMA/NCCL/compiler/runtime/throughput/collective/all-reduce/scheduling/communication/... × model/training/inference/tensor/storage/...` 返回 0/0/0；过窄词表不能识别标在 LG 的 #892，因此按下面的负载优先条件补查，而不全读所有系统行。IR/MA/AI 的检索/工具/协作与语言/查询等交集返回 4/0/2；CV/RO 视觉语言、动作和场景生成词与生成/语言等交集返回 6/0/6。#576、#484 已下钻确版且收录，#859、#994 完成确版修订核验，见主稿 §4。三个分母是有交集的标题线索数、含可能范围外项，既不是去重候选数也不证明对应主题已闭。

系统续查：把学科放宽到 `LG/CL/AI/CV/DC/AR/PL/OS/PF/IR/MA` 后，按 `(distributed/decentralized deep learning, all-reduce, gradient compression, model/pipeline parallel)`、`(kernel fusion, GPU-aware, accelerator, activation memory, efficient self attention)`、`(inference engine, serving, cache, model pruning, quantized LLM, efficient deep learning inference)` 三组扫同版题名。训练通信命中 2 New/1 Replace（#138/#391/#892），kernel/memory 1 New（#290）；推理组审入 #74/#920/#984，#698 是电路级 timing-speculation cache、无 LLM 执行链路，其他误命中来自 `serving` 匹配 `preserving`，排除，不计覆盖。新增 #391 已用官方 v1 PDF 恢复（HTML 不可取），#920 已核窗内父子版，见主稿；不把这些选词当作通用系统召回保证。

最后专题复扫：`CL/LG/AI/IR/MA` 与 `long-context/long-range/context-window/position/in-context/document-level`、`retrieval-augmented/knowledge-augmented/retriever/document-retrieval`、`instruction tuning/instruction following/human or task feedback/PEFT/distillation` 三组符合同义题名的 New/Cross/Replace 分别为 1/0/0、0/0/0、2/0/3。长上下文词命中 #58 实为文档级生成文本检测；不以该 0 推断没有检索候选，另循视觉语言/检索语义处理 #344，循模型工具选择处理 #931。后训练筛入 #59/#1039，#239 复用独核，#857/#969 父子对照排除。#172 已定位到传统预测/数据库路径；不扩大到所有文本分类、领域预测或整个 New/Replace 榜。主类历史独立索引的访问限制仍保留。

分类查漏的第二条路径：[arXiv 官方六月 CL 月索引](https://arxiv.org/list/cs.CL/2023-06?skip=0&show=2000)（其余只替换 `cs.<分类>`；LG 在 `skip=2000&show=2000` 读到末页），仅保此日原榜 New/Cross 最小 `2306.07913` 至最大 `2306.09349` 之间的主 ID，用于发现遗漏线索而非归属日。各类“ID 带内/同期 CS 已有” `CL 109/97, LG 289/269, AI 171/156, CV 197/187, RO 46/44, DC 14/14, AR 5/5, PL 2/2, OS 1/1, PF 4/4, IR 22/21, MA 11/10`，跨类不相加。带内不在目标版的跨类去重 35 条，其中 34 条的 ID 在同期归档的 Wed 14 Jun 旧公告版已存在，未重跑旧日；剩余 `2306.08135` 按题录明确范围外，未读需要隔离的正文。它的 DataCite `registered=2023-06-16T16:50:19Z` 不能单独证明归属日，不为非候选再新开日期请求。月索引不补修订事件；Replace 用同期 CS 末段的实际项目与确版父子对读。这里结束作者侧有边界发现，不以月索引或榜号对齐宣称全量覆盖。

## 首批交接

校准只审 3 个入选、2 个排除、该版时间来源抽样及已知隔离处理。全部候选确版与 Books 处置在主稿 §3/4；不写共享 Books。

| 记录 | 确版/题摘 | 请独核的关键点 |
| --- | --- | --- |
| New #61 `2306.08129v1` | [§3、App.A/B 表 3](https://arxiv.org/html/2306.08129v1#S3) | 状态约束和人类示例不可分算；两套准确率的列与子集；预计算边界；Ch79 处置 |
| New #74 `2306.08162v1` | [§3、§4.2 表 2、§4.3–4.4](https://arxiv.org/html/2306.08162v1#S3) | 冻结量化基座与任务 LoRA 的先后及不同职责；压缩比、PPL 和 kernel dtype 不互换；Ch30 处置 |
| New #290 `2306.08667v1` | [§2–5、App.C/D](https://arxiv.org/html/2306.08667v1#S2) | batch/指标/模型边界、表 1 WER 反例；不能迁到 decoder serving；Ch22 处置 |
| New #18 `2306.07998` | 同期原榜题摘：古籍排印归属，合成字形损伤数据、图像配对、域内专家验证 | 专门数据构造与域内识别有贡献，但未显示项目所需的通用生成、表示或模型系统取舍；不是“没有方法” |
| New #143 `2306.08302` | [作者题摘](https://arxiv.org/abs/2306.08302v1)与同期原榜 | 整理 KG-enhanced LLM、LLM-augmented KG、双向协同三条路线；不是新检索接口、训练机制或直接实验反证 |

时间抽样可选择一份 Wed 14 Jun 旧版、早晚两份 Fri 16 Jun 以及 #61/#74/#290 的 New 段。其余专题先不要求独核者重扫。机构抽样见下，整日未签。

## 具名修订停点

下面只记目标版 Replace 的实际家族及作者历史字段；提交时刻不是公告时刻。不沿今日 latest 回填结论。

| 榜号 | 窗内子版与提交 UTC | 当前证据 / 下一步 |
| --- | --- | --- |
| #859 Distilling VLMs into Embodied Agents | [v1→v2](https://arxiv.org/abs/2301.12507v2)，06-14 14:04:50 | 已进 §3/4；父版本就有轨迹重标，子版新 App. B/C 验模拟标签比较与颜色变化 |
| #857 OOD Robustness with PETL | [v3→v4](https://arxiv.org/abs/2301.11660v4)，06-14 03:12:50 | 排除本次修订：两版 11 页，直接对读近/远 OOD 与 PETL 结果；抽取正文的词频差仅作者、机构/通讯说明、页首版号日期及对应脚注错位，没有新模型条件或结果，不把版式变化当实质修订 |
| #860 BLIP-2 | [父 v2](https://arxiv.org/pdf/2301.12597v2#page=7)→[子 v3](https://arxiv.org/pdf/2301.12597v3#page=7)，06-15 07:57:29 | §3 两阶段 Q-Former、Table 2 零样本对照和 §5 few-shot 未改善 VQA 的判断未变。Table 4 列头与 [PMLR 正式版](https://proceedings.mlr.press/v202/li23q/li23q.pdf#page=7)实际对读见[日报 §5](../../17/README.md#5-缺口与下一步)：同分异 split，是评估归属冲突，不归为排版，不计候选、Books 或覆盖；待作者评估产物或明确官方勘误 |
| #892 DeAR | [v1→v2](https://arxiv.org/abs/2302.12445v2)，06-15 06:19:25 | 两版 PDF 已读，v1 已有图 11；v2 §VI-I 新 Eq. (7)–(9)。证据及有条件 PRE 已独核；[Ch36 实稿 POST 通过](./INDEPENDENT_FIRST_BATCH.md#写后复核通过) |
| #916 LLaMA-Adapter | [v1→v2](https://arxiv.org/abs/2303.16199v2)，06-14 17:31:32 | 已进 §3/4；零初始化机制非新增，子版 §4.4 和 App. B 的跨任务对照是本次差额 |
| #920 FP8 vs. INT8 | [v1→v2](https://arxiv.org/abs/2303.17951v2)，06-15 08:14:02 | 已进 §3/4；父 v1 §3.2 的 FP32 跨设备建议和子 v2 §3.3 的未知位宽对照。门数估算两版均在 Fig. 3；v2 正文误指 Fig. 1（两版均为加速器示意），不作新实测 |
| #931 OpenAGI | [v2→v3](https://arxiv.org/abs/2304.04370v3)，06-14 16:59:50 | 已进 §3/4；父 v2 已有任务反馈与非线性组合，子 v3 §5.5/Table 2 新普通任务提示对照；只采输入/输出说明与质量差额，不采开放动作执行 |
| #969 InstructBLIP | [父 v1](https://arxiv.org/pdf/2305.06500v1)→[子 v2](https://arxiv.org/pdf/2305.06500v2)，06-15 08:00:18 | 排除本次修订：§2.2/2.3 的 13+13、两种 held-out 和 instruction-aware 训练接口在父版已述，子版重写并补齐 BLIP-2 初始化顺序/零样本模板；表 2 FlanT5-XL 的 GQA 完整/去指令察觉均为 48.4/45.9，模板补充不等新机制或新切分 |
| #984 LLM-Pruner | [v1→v2](https://arxiv.org/abs/2305.11627v2)，06-14 08:05:02 | 已进 §3/4；App. C.1 新局部/全局排序，C.2 新逐任务表；不倒授新结构规则 |
| #994 LaVIN | [v1→v2](https://arxiv.org/abs/2305.15023v2)，06-15 07:02:41 | 已进 §3/4；子版 Eq. (6) 修正投影顺序；两版偏置定义行都将 `bd` 误写为重复 `Wd`，保留为残余符号笔误，不推运行或已验代码变化 |
| #999 Scaling Data-Constrained Language Models | [v2→v3](https://arxiv.org/abs/2305.16264v3)，06-15 13:20:45 | 已进 §3/4；版本原记录 App. W 与 App. P 图 19–20，覆盖评估人口而非重收旧 scaling law |
| #1039 INSTRUCTEVAL | [v2→v3](https://arxiv.org/abs/2306.04757v3)，06-15 05:08:56 | 已进 §3/4；子 v3 Table 5 逐项相对基座差的新公开反侧；不把超过 60 个排行榜模型、原始绝对分或旧协议算新贡献 |
| #1059 STARS | [父 v1](https://arxiv.org/pdf/2306.06770v1)→[子 v2](https://arxiv.org/pdf/2306.06770v2)，06-15 15:05:51 | 排除本次修订：两版均 30 页，逐页抽出的可见文字归一空白后只有首页 arXiv 版号与印刷日期不同；无新可见文字机制、公式/表项的发现，不由文本比较证明 PDF 原始字节或图片逐像素相同 |

续批 New #239 [MiniLLM v1](https://arxiv.org/html/2306.08543v1) 已审：请独核 §2 / Eq. (5)–(7) 的混采近似、§3.4 消融与 Ch31 不改，不用晚期 v6 表列。New #330 [多语双制品 v1](https://arxiv.org/html/2306.08756v1) 已审：§2.1/App.D 的 11 TU 和表 2/3 各自比较行、Ch28 不改。它们不是首批校准项。

New #138 [A2CiD2 v1](https://arxiv.org/pdf/2306.08289v1) 已审：§3 的双态与连通/Poisson 条件、§4 的共享种子、ImageNet 表 4 的事件比和反侧；Ch36 不写，未核代码。Cross #631 [`2306.08133`](https://arxiv.org/abs/2306.08133) 排除本窗重复事件：[IEEE 正式作者会议信息](https://resourcecenter.ieee.org/conferences/icassp-2023/spsicassp23vid1736)日期 2023-06-07，已公开同一跨段上下文与非树 lattice 差额；同期 CS Cross 日期仍 06-16，不改旧日。Cross #693 [`2306.09313v1`](https://arxiv.org/abs/2306.09313v1) 只查普通语音评估题摘，第二遍词汇纠正是在已识别字词上改说话轮次标签，证据限所列数据，未呈现通用模型/运行时接口变化；不进候选，不读应用录音或原件。

New #278 [可变尺寸生成 v1](https://arxiv.org/html/2306.08645v1) 已审：Eq. (7)、Algorithm 1、表 1 与 6.2.2 分母，Ch14 不改。New #331 [InfoDiffusion v1](https://arxiv.org/html/2306.08757v1) 已审：§4/5 的辅助 `z` 与聚合后验、表 2 的不同采样方法、Appendix D 表 10 的反侧，Ch23 不改。

New #279 [Language to Rewards v1](https://arxiv.org/html/2306.08647v1) 已审：两个模拟设备、17 任务及 best-of-N 分母和实机边界，后续 v2 提交已越北京窗；Ch26 不改。New #294 [World-to-Words v1](https://arxiv.org/html/2306.08685v1) 已审：词还原与区域定位分账、表 3 步数口径及表 4 零例反侧；Ch23 不改。New #585 [`2306.09309`](https://minknowledge.github.io/) 对读同期题摘与作者页：给合作博弈中按相同最优反应划分伙伴策略，并以受控游戏展示；明确有形式贡献，但所核是固定策略空间/最优响应的理论分解，不提供本窗目标的模型驱动协作、消息选择或运行时接口，不入 §3。

New #172 [`2306.08367v1`](https://arxiv.org/pdf/2306.08367v1) 排除：§3.2–3.3/§4.3/§6 的线性算子及树模型下推发生在星型关系查询、合成表/传统预测流水，确有避免 join 中间态物化的具体贡献，但没有把代数与资产接口绑定到 Transformer/LLM 执行计划或系统路径；317× 也不是后者提速。New #344 [`2306.08789v1`](https://arxiv.org/html/2306.08789v1) 入选并读完必要证据，重点为两级图文检索、同一任务/编码器的反侧与整集计时范围，不重做已验候选。

### DeAR 写前提案

以下为初稿留存，非 POST 对象。[独立有条件 PRE](./INDEPENDENT_FIRST_BATCH.md#额外证据与-ch36-写前条件)后，经主协调授权，唯一 owner `TRAIN-DISTRIBUTED-TRAINING` 的 [Ch36「Data Parallel 获得与付出的东西」](../../../../../books/part-04-training-system/36-distributed-training.md#data-parallel-获得与付出的东西)在 backward bucket 后、训练不变量前落盘单段 `SF-2023-ARXIV-2302-12445`，未写 Ch41 或章末注。[独立实际 POST](./INDEPENDENT_FIRST_BATCH.md#写后复核通过)已通过，仅接纳该段。下列旧预稿不代表保存版本：

> 如果反向的桶已开始通信、但仍留一条归约尾巴，可以把同一梯度 AllReduce 的两阶段分别放进前后两步：反向计算依次发各层 ReduceScatter，下一轮前向在实际读该层前等待其 AllGather 和相应参数更新，同时尽量提前发后续层的 AllGather。要保存同一梯度归约的数学语义和读到的权重版本，数值一致性另验；若验证或保存发生在下一轮前向之前，先完成延后的通信和更新。不同 rank 仍须按一致的通信顺序执行，不能把未更新的层当成新权重。
>
> [DeAR 的受限修订](https://arxiv.org/pdf/2302.12445v2#page=10)将“另有一个前向重叠区间”与“实际缩短训练步”分开：按其理想重叠模型、两半通信同耗时且反向时间为前向两倍，若 AllGather 不比整个前向更长，已有路径可覆住归约，该模型的节省为零；其余情况的节省至多一个前向时长。合并桶能减少启动次数，却可能拉长等待完整桶和首层可用权重的时间。应实测桶、临界路径、缓冲和实际争用，连同跨步更新、验证前排空与收敛一起检查。局部 CNN/BERT 测量或理想上界不保证其它拓扑更快；预算或语义不合仍保留原 backward bucket AllReduce。

书写证据：父 v1 已有调度/图 11；06-16 公告的 v2 §III-B 要求全部 RS 同步后才开始 AG，§V-B Listing 1 只演示 SGD 的验证前排空，§VI-I Eq. (7)–(9) 补理想条件模型。保存排空、跨层状态和数值约束是设计判断，不是作者实现保证。反例：两层归约梯度 `(3,4)`、全局裁剪阈值 `1` 时第一层应为 `3/5`；只看已就绪第一层会得到 `1`。故不授权层局部就绪时直接执行全局裁剪。未核代码或复现，不签端到端收益及位级一致；不替代独立 POST。

## 首轮机构证据与恢复

- OpenAI：Research 官方入口及 RSS，解析 1,481 条。前界近邻为 2023-06-13T07:00Z 的 API 公告，后界为 2023-06-28T07:00Z，`[2023-06-15 16:00Z, 2023-06-16 16:00Z)` 中 0。仅按官方可见清单并非所有站外公开材料。
- Google：六月份 [Research 目录](https://research.google/blog/2023/06/)第 1/2 页日期 06-29 至 06-09，06-18 与 06-15 相邻；直接读 06-15 项页头，以官方日期标签处理，不补造未披露时分。[DeepMind 16 Jun 官方项](https://deepmind.google/blog/youtube-enhancing-the-user-experience/)确有日期及正文，但主要介绍已有技术用于 YouTube 的应用，不由文章日期反推部署时刻。AVIS 按作者稿计一次；下文保留后续分页收止。
- Meta：官方 WordPress 查询字段只取 `link/date_gmt/title`，收到一条 `Voicebox` 题录 `2023-06-16T15:01:09Z` 即 `2023-06-16T23:01:09+08:00`；FAIR 博客名义日期同日。该项隔离，只存题录/日期；不读原件、演示，不计候选、证据或 Books，不能用于覆盖断言。
- Anthropic：官方 [sitemap](https://www.anthropic.com/sitemap.xml) 当前含 642 个 URL，其中 289 个 `/news/` URL，不提供可替代 `publishedOn` 的逐篇公开日期。现页 SSR 的可读 2023 日期只有 4 个，近邻含 06-13、未含 07-11；请求 News `?page=34` 的 `publishedOn` 集合相同。[Wayback nearest](https://archive.org/wayback/available?url=anthropic.com%2Fnews&timestamp=20230616) 只有 2024-01-17 最近回放，TLS 未取回。隔离缺历史日级目录，不从筛到的现页项目推断零个；以后只用有旧日期的官方索引/快照重开本源。
- DeepMind：旧 `deepmind.com/blog` 目标日 CDX 200、空记录；现行 [官方 RSS](https://deepmind.google/blog/rss.xml) 解压 XML 后 100 条，末两条发布为 2026-03-25，不能支持 2023 的零命中。见下方实际历史分页。MiniMax 的[中文技术博客](https://www.minimaxi.com/blog) 200，HTML 无目标日期字面值；仍缺旧发布记录。
- Seed：从官方现页主 JS 的 `get_article_list_v2` 定位同源列表，用 `publish_year=2023`,`count=10`,`page_token=0/10` 与 `x-tt-locale: US/CN`；类型 1 英文 `total=11`，实际取两页 10+1，`has_more=false` 止，全部 `ArticleMeta.PublishDate` 转北京为 2023-02-20～12-12，无目标窗。类型 1 中文、类型 2–4 中英文均 `total=0`，不是英文论文的替代；类型 2 英文 2025 正控 4 页 40 条。只保当前官方历史目录覆盖，不扩推团队历史或恢复异源。
- 智谱及百度：GitHub API 定点窗查询限流 403；实际改读 [ChatGLM-6B main](https://github.com/THUDM/ChatGLM-6B/commits/main/?since=2023-06-15&until=2023-06-17) 和 [PaddlePaddle/ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-06-15&until=2023-06-17) 的 GitHub 界面返回 200，内嵌 `commitGroups=[]`、显示无提交。这只限制两个指定分支/日期查询，不能证明本窗无新闻、论文或其它分支发布。源收止仍按日稿 §2。

### 机构收止与重开

- Google：DeepMind 按[实际历史新闻分页](https://deepmind.google/blog/page/11/)定位；第 10 页最早 2023-09、第 12 页最晚 2022-10，夹住第 11 页。核全部五条 2023-06 元数据：06-07、06-12、06-14、06-16、06-20。06-16 的原文已判是应用汇总；没有把文章日期当部署日。Google Research 官方月目录 06-15 项沿页面原标日期，不从不明时区推当日。同源作者稿已按 arXiv 绑定，不做跨源重复候选。
- Meta：[FAIR 博客第 6 页](https://ai.meta.com/blog/?page=6)和新闻中心日窗查询都找到同一题录；第 5/7 页定点日期抽样未见 06-16。这不是声称分页按日无缺，只把已核范围作为来源说明，不将隔离条目作覆盖证明。为避免详情不重新打开独立文章。
- Qwen：官方 [集团 2023 六月季回顾第 4 页](https://data.alibabagroup.com/ecms-files/1532295521/3786c801-0efd-406a-a8a8-3c6934905558/Alibaba%20Group%20Announces%20June%20Quarter%202023%20Results.pdf#page=4)提到季度中的既有模型应用，但未给本日技术增量；现行作者发布表、4 月原始公告，及日界前后限定的发行者检索均未恢复 06-16 技术正文，[发布室归档索引](https://archive.org/wayback/available?url=www.alibabacloud.com%2Fen%2Fpress-room&timestamp=20230616)未找到临近抓取。若同日带日官方技术公告出现，只恢复 Qwen 这一行；不是说家族尚不存在。
- DeepSeek：现行 News 与作者模型许可给出的最近可用老线索晚于六月；[DeepSeek-Coder 作者许可](https://github.com/deepseek-ai/deepseek-coder/blob/main/LICENSE-MODEL)为 2023-10-23，不能用该日期推公司成立或所有模型的首发。仅恢复能明确日期的官方研究/作者发布历史，不以第三方回顾替代。
- Moonshot / MiniMax：官方 Kimi 主页/平台目录不交付目标月清单；最接近目标的网页存档分别只有 2023-12-10 / 2024-01-12 元数据，实际回放 TLS 不可取。MiniMax 挂名站点及中英博客没有目标日；发行人正式披露的六月产品仅月粒度，不是模型技术证据。仅在有带日的原始模型、训练、运行时技术材料时重开对应行。
- ERNIE：官方[模型介绍](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)与[季度公告](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results/)共同绑 3.5 在 2023-05 已内测/推出；这不确定 06-16 是否公开更新 API。[千帆日志「2023年6月」](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023年6月)公开了当月字段和接口变化却无当日，历史新闻最近 06-10 抓取但回放未拿到页面。因此只保该日的 API 归属缺证，重开需同时带更新内容和日期的公告、SDK 精确标签或网页快照。
- 其余入口的已执行现页检查、下一步或恢复目标见主稿 §2，不能把现页 HTTP 成功或没有日期字符串当作历史零命中。
