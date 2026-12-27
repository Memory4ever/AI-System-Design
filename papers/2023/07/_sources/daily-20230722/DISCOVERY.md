# 2023-07-22 Daily：发现记录

当前对话负责 07/22 报告及其 `_sources`（作者）；独立准入、终审及共享 Books 写入需另行协调。本窗为 `2023-07-21` 北京时间，即 `[2023-07-20T16:00:00Z, 2023-07-21T16:00:00Z)`；不使用 Catchup，不重跑邻日。以下均为本次实际读取，不代表独立复核。

## 三类同期原榜

| 分区 | 当榜回放 UTC | 读回的组段、边界 | 原件 SHA-256 |
| --- | --- | --- | --- |
| CS | [07:02:22](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new)、[15:41:02](https://web.archive.org/web/20230721154102id_/https://arxiv.org/list/cs/new) | 两份均显示 Fri, 21 Jul 23，正文逐字节相同、首 ID 有序比较一致；New #1–396，Cross #397–451，Replace #452–678，678 个不同 ID，至最后一条。 | `ec49ae883f0d606b8b7075589fd7973b11dda466da345fadad74f55390645203` |
| eess | [15:56:40](https://web.archive.org/web/20230721155640id_/https://arxiv.org/list/eess/new) | 同期 Fri 榜；New #1–38，Cross #39–70，Replace #71–97，97 个不同 ID，至最后一条。 | `6cb3744adf55e7637508fb7515dc5a7293000c9329fab3958a04d65219500ef4` |
| stat | [15:46:37](https://web.archive.org/web/20230721154637id_/https://arxiv.org/list/stat/new) | 同期 Fri 榜；New #1–28，Cross #29–52，Replace #53–92，92 个不同 ID，至最后一条。 | `acf6e5fb5098683fb5f0f1d40c13c10805dca5d69195470f373fca06652fd63f` |

入口是 Wayback CDX 的 `arxiv.org/list/{cs,eess,stat}/new`，`from=20230720160000&to=20230721155959&filter=statuscode:200&fl=timestamp,original,digest`；实际分别 138/148/147 条捕获。CDX 是捕获索引，归属使用网页三个公告段自己的日期和 ID，不把抓取时刻当成单篇公开时刻。CS 末条 `15:41:39` 的重放超时，改用同榜 `15:41:02`。前界同窗早段还取得 [CS 16:02:53Z](https://web.archive.org/web/20230720160253id_/https://arxiv.org/list/cs/new)、[eess 16:04:05Z](https://web.archive.org/web/20230720160405id_/https://arxiv.org/list/eess/new)、[stat 16:08:34Z](https://web.archive.org/web/20230720160834id_/https://arxiv.org/list/stat/new)，均是 Thu, 20 Jul 23 的旧公告 (283/37/198、25/25/18、23/14/42)，仅用于确认新旧榜边界，不把它们加入当窗队列。各榜行数不相加为唯一论文数；CS 已覆盖的跨列先按 base ID 归并，eess/stat 只处理主题补件。榜尾已证实；主题筛选不是每行全文审阅。

## 首批：4 个拟入选家族

下表编号均为 [CS Fri 同期原榜](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new) 的 New 锚；这四项均不在 Thu CS 榜。版本页的 submitted 时间只用于验版，日归属由同期公榜确认。已取确版 abs 和 HTML，证据与边界在报告 §4。除专列的具体先行信号外，不据搜索未命中声称全网首发。

| 原榜 | 确版 | v1 投稿 UTC（非公开时钟） | 准入钩子和定点复核 |
| --- | --- | --- | --- |
| [#160](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item160) | [EMQ](https://arxiv.org/abs/2307.10554v1) | 07-20 03:36:13 | §3/§4、表 1/4：测量 bit 配置中的代理排序能力；代理搜索不代表端侧 latency 获益。第三方按 arXiv 日戳编目的页面不是更早的原始发表。 |
| [#278](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item278) | [Meta-Transformer](https://arxiv.org/abs/2307.10802v1) | 07-20 12:10:29 | §3.2–3.4、表 2–4：共享 encoder 不是联合跨模态训练。作者仓库明载 07-08 初始化；不能把初始化当技术全文公开，继续核项目页/仓库实际提交内容日期，不称资产同步。 |
| [#333](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item333) | [FLASK](https://arxiv.org/abs/2307.10928v1) | 07-20 14:56:35 | §3/§5、表 2/3：实例级技能 rubric 及分技能人机一致性；不把单一模型 judge 当成人。 |
| [#396](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item396) | [L-Eval](https://arxiv.org/abs/2307.11088v1) | 07-20 17:59:41 | §§3–6、表 2–4：按题型划分评价路线，测到长输入有负例和裁判长度偏好。 |

## 首批排除和日期隔离

- CS New [#6](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item6) `2307.10188`：LLM 分类简短综述，无新机制或可归因的比较实验，不占候选。CS New [#98](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item98) `2307.10422`：降水临近预报；本窗不扩到天气业务的潜空间扩散应用。CS New [#171](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item171) `2307.10574`：以工程施工的资源、进度和现金流为目标的控制实例，不是模型训练、推理或 Agent 平台机制。
- CS New [#80](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item80) [IncDSI v1](https://arxiv.org/abs/2307.10323v1)：[同稿 PMLR 页面](https://proceedings.mlr.press/v202/kishore23a.html) 的 `citation_publication_date=2023/07/03` 与会期 `23–29 Jul` 不同；另有 [ICML OpenReview 同稿](https://openreview.net/forum?id=OYFeXaUzzr)，网页遇验证页。稿件虽见本窗 New，先不纳入；定点核 OpenReview 版本公开时钟及 PMLR 卷元数据/单篇历史，不以会议日覆盖原件或以元数据单字段结束核验。
- CS New [#90](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item90) [TokenFlow v1](https://arxiv.org/abs/2307.10373v1)：[作者项目页](https://diffusion-tokenflow.github.io/) 和 [作者仓库](https://github.com/omerbt/TokenFlow) 有可核的早期资产线索。视频平台日签为 07-20，不单凭平台时区不明的日签判断 BJT 或论文公开；待核项目页/仓库初期实际内容，未列入首批。
- OpenAI [Moving AI governance forward](https://openai.com/index/moving-ai-governance-forward/)：RSS 明示 07-21 07:00Z；公开的是治理承诺，不是新模型、可重现评估或实际运行中的新系统协议。本窗记录但不列候选。

## 机构来源初始停止点

OpenAI RSS 取 1,487 项，按 `pubDate` 扫完窗口，唯一当窗项为上述治理文。其他机构的同窗 CDX 查询（在三类榜参数上加 `collapse=digest`）对 `openai.com/research`、`www.anthropic.com/research`、`research.google/pubs/`、`www.deepmind.com/research`、`research.facebook.com/publications/`、`qwenlm.github.io/`、`www.deepseek.com/`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`seed.bytedance.com/en/public_papers`、`ernie.baidu.com/blog/zh/`、`www.minimaxi.com/blog` 都是 HTTP 200、无行；结果仅限查询路径及捕获范围。另已取 Anthropic Alignment 主页、Google 原生 2023-07 月报目录、Meta Newsroom 当窗查询、Seed 2023 年 API（论文 11、博客 0，两路 `has_more=false`）、ChatGLM2-6B 和 PaddlePaddle/ERNIE 指定分支当窗 commit 空数组；这些不是机构全覆盖。逐项原件与必要的替代路径尚在回查。混元维持暂停，不擅自恢复。

## 定点恢复进展（待并入主稿）

- #278：实际读回 [同期项目页](https://web.archive.org/web/20230721004817id_/https://kxgong.github.io/meta_transformer/)（07-21 00:48:17Z、HTTP 200），和 [窗口前 07-18 的项目树版本](https://github.com/kxgong/meta_transformer/blob/ecbd7b50f7f40c7cc943347a85b1d4ac7f652e76/index.html) 字节数相同，均有同名项目与摘要但未见论文链接。项目页仓库 06-09 建立；同窗 07-21 15:18:15Z 的[提交](https://github.com/kxgong/meta_transformer/commit/42081cb97f73f72cf3381e143d00ba7a7b80144c)实际添加 arXiv 链接。CDX 从 06-09 到 07-21 只返回上述项目页捕获。早项目内容不能当全文已公开，也不能把论文日当作仓库、项目首次建立日。
- #90：读回 [同窗项目页](https://web.archive.org/web/20230721085203id_/https://diffusion-tokenflow.github.io/) 及其 [同窗原 PDF](https://web.archive.org/web/20230721085210id_/https://diffusion-tokenflow.github.io/TokenFlow_Arxiv.pdf)，均为精确时戳 200。原仓库 [07-19 18:24:33Z 提交](https://github.com/diffusion-TokenFlow/diffusion-TokenFlow.github.io/commit/675e5d8d067b4b5e96634832affa7e534dd2571b) 已加入本地 PDF 链接和同体积文件。当前实取旧提交 PDF、同期捕获 PDF、arXiv v1 PDF；下一步比对 SHA/页首和正文，区分提交/部署/同期公开原件，不靠视频日期作裁决。
- #80：公开 [PMLR 源仓库提交](https://github.com/mlresearch/v202/commit/2b93c4af27abbb7dd9406219ca3b815ecb3243c7) 的该篇路径记录为 07-03 08:54:02Z，与单篇 `citation_publication_date` 同日；已取正式 PDF。PMLR 单篇 CDX 至 07-21 无捕获；OpenReview v1/v2 两 API 均 403。07-21 并非没有日期反证，暂不入选。待核公开提交对应的正式正文及其他同时代见证，不把 07-23 会期当作 PMLR 上线日。
- 机构：Google Research [原生 2023-07 目录](https://research.google/blog/2023/07) 读到 9 张日期卡（6、7、10、11、13、18、20、23、26 日），原 HTML 分页容器为空、无 Next；[Google at ICML](https://research.google/blog/google-at-icml-2023/) 是 07-23。DeepMind [气候综述](https://deepmind.google/blog/using-ai-to-fight-climate-change/) 明示 07-21，读核心为天气、气候、能源既有项目合记，排除为本窗新增系统机制。Anthropic [Alignment July 分段](https://alignment.anthropic.com/) 只有 07-18 两条，不替代全 Research；[Meta 官方发布](https://about.fb.com/news/2023/07/llama-2/) 日期 07-18，不按本日报重复归属。Seed API 宣称 `total=11/0` 与实际返回数一致，论文日期最近两界 #15 06-13、#29 08-28；不据现代目录证明机构历史遗漏为零。[Qwen 官方技术备忘发布清单](https://github.com/QwenLM/Qwen/blob/main/README.md) 的 Qwen-7B/Chat 是 08-03，不能提前；[MiMo 发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3) 的首个开源 MiMo 为 2025-04。DeepSeek 官方仓库、Moonshot changelog、MiniMax 发行人 PDF 已实取，尚待提取适用边界；不先判机构全来源状态。

## 后批具名停点（非准入签收）

已获取并定点读确版：CS New #38 [LLM 不确定性](https://arxiv.org/html/2307.10236v1) §4/§5.1–2（普通 NLP 的不确定性与正确性，不扩到风险操作）；#106 [Thrust](https://arxiv.org/html/2307.10442v1) 表 1–3（自适应检索和 BM25 对照、检索比例不等于端到端时延）；#170 [Invalid Logic](https://arxiv.org/html/2307.10573v1) §3 图 2–4（BBH 中逻辑无效链的受控负证据，保留 ICML workshop 日期核查）；#267 [LTMP](https://arxiv.org/html/2307.10780v1) §§3.3/4.6–4.7、表 6（Pixel 7 单输入实测、不同 batch/硬件不外推，核会议原件）；#338 [PASTA](https://arxiv.org/html/2307.10936v1) 图 2–3、表 1/2（轨迹分量 token 化和下游对照，不写成通用具身模型）；#368 [Factual Knowledge Boundary](https://arxiv.org/html/2307.11019v1) 表 2/3 和图 2/3（检索证据质量与自报置信度并不等同）；#372 [Embroid](https://arxiv.org/html/2307.11031v1) §§4–6、表 1/2（邻域预测要有表征标签平滑性；二分类，不泛化到生成）。CS Cross #444 与 eess New #35 同一 [Globally Normalising the Transducer](https://arxiv.org/html/2307.10975v1)：v1 表 2 LibriSpeech test-clean WER 3.55%→3.16%，非流式 2.67%；发射相对时延不是推理墙钟，训练成本另见 §4.1/附录 B。没有重复计数。以上等待首批校准后结案。

CS #206 [AAAI QFD 正式稿](https://ojs.aaai.org/index.php/AAAI/article/view/26354)、#273 [CVF VLN 官方稿](https://openaccess.thecvf.com/content/CVPR2023/html/Yang_Behavioral_Analysis_of_Vision-and-Language_Navigation_Agents_CVPR_2023_paper.html) 有早期正式全文，需按同核心而非只看 arXiv New 结案。Replace #670 Outlines 已取 [v1](https://arxiv.org/html/2307.09702v1)/[v2](https://arxiv.org/html/2307.09702v2)，继续核差量；#551 ThoughtSource 的榜面说明为 added datasets, formatting，不应借 v2 对应另一次历史修订直接判掉。CS 主题标题查得到的提名继续按 ROADMAP 划界，eess/stat 标题跨列补查未见这批之外的同主题硬增量，但还没有完成类别/同义词补检停点。临时原件目录 `/private/tmp/asd-0722-x94l9hx9`。

## 具名后批与确版边界

[CS 当榜](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new) 与 [eess 当榜](https://web.archive.org/web/20230721155640id_/https://arxiv.org/list/eess/new) 定点交接；下列时刻是 v1 提交 UTC，不用作公开归属。方法与对照已逐项写入日报 §4，仍待非作者复核。

| 当榜位 | 精确版本 / 投稿 | 日期边界与读回处 |
| --- | --- | --- |
| [CS New #38](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item38) | [2307.10236v1](https://arxiv.org/abs/2307.10236v1) / 07-16 08:28:04 | 早投稿不是更早公告，20 日榜不含；仅普通 NLP §§4、5.1–5.2、表 4。 |
| [CS New #106](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item106) | [2307.10442v1](https://arxiv.org/abs/2307.10442v1) / 07-19 20:16:46 | [NeurIPS 2023 正式稿](https://proceedings.neurips.cc/paper_files/paper/2023/hash/dd058e9ec9dc012a273594d717c46ef3-Abstract-Conference.html)不改当天 arXiv 日期；§2.2、表 1–3 各自对照。 |
| [CS New #170](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item170) | [2307.10573v1](https://arxiv.org/abs/2307.10573v1) / 07-20 04:28:53 | [ICML workshop 收录页](https://klr-icml2023.github.io/papers.html)列同题名和作者，不链接一份更早日期的正文。§3、图 2–4 的语义归因。 |
| [CS New #338](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item338) | [2307.10936v1](https://arxiv.org/abs/2307.10936v1) / 07-20 15:09:06 | [NeurIPS Workshop 稿](https://openreview.net/pdf?id=pxK9MWuFF8)为后续会议；图 2–3 与表 1/2，不拼到后续扩写版。 |
| [CS New #368](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item368) | [2307.11019v1](https://arxiv.org/abs/2307.11019v1) / 07-20 16:46:10 | 当窗榜证，§3.2–3.3 与表 2/3 的样本条件。 |
| [CS New #372](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item372) | [2307.11031v1](https://arxiv.org/abs/2307.11031v1) / 07-20 17:07:28 | 当窗榜证；§§4–6、表 1/2 的二元样本和采样分母。 |
| [CS Cross #407](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item407) / [eess New #4](https://web.archive.org/web/20230721155640id_/https://arxiv.org/list/eess/new#item4) | [2307.10274v1](https://arxiv.org/abs/2307.10274v1) / 07-18 06:45:43 | eess New 确认公告；[IEEE 后续全文](https://ieeexplore.ieee.org/document/10389617)不替换确版；表 1/2 两种输入条件。 |
| [CS Cross #444](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item444) / [eess New #35](https://web.archive.org/web/20230721155640id_/https://arxiv.org/list/eess/new#item35) | [2307.10975v1](https://arxiv.org/abs/2307.10975v1) / 07-20 16:04:07 | eess New 确认公告，与 CS 相同 ID；§§3–4、表 2 质量/发射/训练三轴。 |

## 本窗 Replace 确版差额

- [CS #670](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item670) Outlines：20 日前界 CS New #79 是 [v1](https://arxiv.org/html/2307.09702v1)，07-19 01:14:49Z 投稿；本窗 Replace 与 [v2](https://arxiv.org/html/2307.09702v2) 07-20 00:40:41Z 投稿相符，v3/v4 是 8 月。v1 已有 FSM 索引、§4.1 的 PDA 扩展和与 Guidance 的 regex runtime 对比；v2 §4.2 才增加词表 token 跨 terminal 和解析状态时的反例及索引方案。计重要修订，不重计 v1 机制，不把讨论或 regex 的计时当成 CFG 实测性能。
- [CS #551](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new#item551) ThoughtSource：20 日前界 Replace #395 的 `added datasets, minor restructuring` 精确对应 [v3](https://arxiv.org/abs/2301.11596v3)，本窗的 `added datasets, formatting` 对应 [v4](https://arxiv.org/abs/2301.11596v4)，后续 v5 的 07-27 投稿不属于此榜。比较 v3/v4 确版 PDF 812 行提取文字，差异仅为第 4–9 页页眉位置；未见新增数据家族、指标、机制或更正。不把 v3 对早版的增补算作今天，不收入正表。

## 已定点裁决的窗外正文

- #90 TokenFlow：[GitHub 公共事件原档 2023-07-19-18 UTC](https://data.gharchive.org/2023-07-19-18.json.gz)，PushEvent `30537362884`，`public=true`，`created_at=2023-07-19T18:24:45Z`，repo `diffusion-TokenFlow/diffusion-TokenFlow.github.io`，`payload.head=675e5d8d067b4b5e96634832affa7e534dd2571b`；精确对应增加论文 PDF 的[作者提交](https://github.com/diffusion-TokenFlow/diffusion-TokenFlow.github.io/commit/675e5d8d067b4b5e96634832affa7e534dd2571b)。该树中 PDF 和 [07-21 08:52:10Z 站点 PDF](https://web.archive.org/web/20230721085210id_/https://diffusion-tokenflow.github.io/TokenFlow_Arxiv.pdf)字节相同（SHA-256 `c94ec63654339e99752e54a4a07a21f9347d3da92ad88087e495cff8a701d187`）。同 [arXiv v1](https://arxiv.org/pdf/2307.10373v1) 去 arXiv 标识并规整空白后 11 页提取文字全同；不声称图像或字节与 arXiv 相同。故至少 07-20 BJT 同正文已公开，不收入 07-21；不声称那就是最早时刻。YouTube 原始结构日时 `2023-07-20T21:17:59-07:00` 反而在本窗，不能顶掉更早的全文。
- #278 Meta-Transformer 的窗前项目页不是全文：同样用公共事件原档 [2023-07-18-10 UTC](https://data.gharchive.org/2023-07-18-10.json.gz) 核 `30494748224`（07-18 10:02:29Z、`public=true`、head `ecbd7b50f7f40c7cc943347a85b1d4ac7f652e76`）。提交对应的 HTML 和与同期 `00:48:17Z` 项目存档字节一致，只有项目标题/介绍/呈现，无作者论文链接；`42081cb` 实际加入 arXiv 链接且仍在窗内。早公示项目与后论文公告分事件，维持本窗候选。
- #206 QFD：AAAI [出版元数据](https://ojs.aaai.org/index.php/AAAI/article/view/26354)日期 06-26；原始 [正式 PDF](https://ojs.aaai.org/index.php/AAAI/article/download/26354/26126)的量化特征 teacher、图 1/2 和 CIFAR-100 表 1 均见 arXiv v1。#273 VLN：同题 CVPR 单篇 [六月报告 slide](https://cvpr.thecvf.com/media/cvpr-2023/Slides/21280.pdf)与[正式全文](https://openaccess.thecvf.com/content/CVPR2023/papers/Yang_Behavioral_Analysis_of_Vision-and-Language_Navigation_Agents_CVPR_2023_paper.pdf)，正式稿已有 RxR 轨迹干预图 1 及停止、转向、目标类别对照。两者非本窗首次公开；未见 arXiv v1 给上述核心增加可分离的本窗事件，不重收。

## 来源和主题第二遍停止点

- 按 `cs.CL/LG/AI` 的语言建模、提示、上下文、注意力与 token 粒度；`cs.DC/AR/PL/OS/PF` 加 `cs.AI/LG` 的训练并行、运行时、kernel、量化、内存与执行；`cs.CV/RO/AI/LG` 加 `eess.AS/IV`、`stat.ML` 的多模态、扩散、音频、轨迹；`cs.IR/MA/AI/CL/RO` 的补知识、工具、检索与状态机，对三榜各组执行第二遍分类+题名交集。初选机械命中 CS 44/3/18，eess 2/5/1，stat 0/0/0，合并 65 个不同 ID，后以题摘、具名原件和反证裁处。这是可重复取线索的停点，不是候选或收录数；#267 LTMP、#285 BoxDiff、#291 EDICT 相关版本、#305 图表任务、#326 熵/重建、#388 语言引导编辑及未定 Replace 需继续裁决，不能用关键词零命中收口。风险主题仅据题名留排除，不取攻击、规避、合成生物或密码分析技术内容。
- [Meta AI Blog 07-21 07:41:46Z 存档](https://web.archive.org/web/20230721074146id_/https://ai.meta.com/blog/)首屏当时的最新日期卡是 07-18 Llama 2，后为 07-14 CM3leon；另有 Newsroom 窗口空结果和 FAIR Publications 最近 07-13 的历史快照（不当本窗原件）。以列表顺序收闭博客，不把它冒充 FAIR 全目录。
- [Anthropic Research 07-14 快照](https://web.archive.org/web/20230714220622id_/https://www.anthropic.com/research)已下载但在目标窗前；[Alignment 目录](https://alignment.anthropic.com/)明确把两篇列在 07-18，没有 07-21 项。[公司 07-26 日期页](https://www.anthropic.com/news/frontier-threats-red-teaming-for-ai-safety)回述加入 07-21 承诺；只用于确认承诺为治理事件，不采用安全测试技术内容。缺同日技术目录，不外推全覆盖。
- [DeepSeek-LLM 官方库](https://github.com/deepseek-ai/DeepSeek-LLM)结构元数据给 `createdAt=2023-11-29T11:07:49Z`，不以晚建库证明全机构 7 月无资料；Kimi 官方历史 changelog 最早是 2024 条目，[Moonshot 官方里程碑](https://www.moonshot.cn/)明确机构在 2023 春已创立，不写“不适用”；两者同期站档仍缺。MiniMax 中英博客同窗 CDX 均无 200，[发行人披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100025.pdf#page=271)只把 Talkie App、Web 放在 6 月、12 月，既不证明当日有技术首发也不证明无资料。

## 末批具名裁决与停止边界

以下锚均可在 [当窗 CS 原榜](https://web.archive.org/web/20230721070222id_/https://arxiv.org/list/cs/new) 定点复看。New #89 `2307.10350v1`（07-19 17:47:12Z 投稿）、#240 `2307.10711v1`（只读普通生成 §§3.1–3.3 及受限风格适配，不取风险实例）、#285 `2307.10816v1`（07-20 12:25:06Z）、#291 `2307.10829v1`（07-10 12:18:18Z，投稿早不改公开日）、#388 `2307.11073v1`（07-20 17:53:46Z）均以本窗 New 入准。#285 有 [ICCV 后续正式稿](https://openaccess.thecvf.com/content/ICCV2023/papers/Xie_BoxDiff_Text-to-Image_Synthesis_with_Training-Free_Box-Constrained_Diffusion_ICCV_2023_paper.pdf)，当前未从中推出早稿日期；BoxDiff 作者仓库的窗前 CDX 为空，不据此证明无早稿。#291 有 arXiv 管理员明确标注与 [2304.11328](https://arxiv.org/abs/2304.11328) 的文本重叠；v1 及历史版的 IIA 优化采样积分，与 #291 §3.3 式 (28)–(29) 新增的双状态精确回算不是同一机制，限定为这项新增加以采用，不把重叠背景当新增或误当撤回。#388 的 NeurIPS 正式稿是后续归档，不凭第三方日签改窗。

| 当窗 Replace | 确版与决定 |
| --- | --- |
| #486 | [2206.10552v2](https://arxiv.org/html/2206.10552v2)，07-20 08:57:20Z。v1 已有 VVT 局部注意力、压缩与分辨率实验，新增 v2 图 8 与表 VII/VIII 的同骨干注意力变体、内存规模实测，按重要修订入选。 |
| #508 | [2210.05335v3](https://arxiv.org/html/2210.05335v3)，07-20 16:24:14Z。v2/v3 的 63 个正文段及 13 套表的可提取行相同，只有图注脚注和致谢标题等呈现变化，不重收 CVPR 模型机制。 |
| #517 | [2210.15960v2](https://arxiv.org/html/2210.15960v2)，07-20 05:49:07Z。v1 的稀疏度相关研究早有；v2 改为 BN 权重偏度与剪枝折点，重新做三族骨干和两类稀疏化，表 3/4 是新边界，按重要修订入选。 |
| #537 | [2212.04246v2](https://arxiv.org/html/2212.04246v2)，07-12 16:27:27Z 投稿，v3 为 12 月。当窗两个 Replace 的 `ViTPose++` 标题/extension 说明与 v2 相符；窗前定点 CDX `abs/2212.04246v2` 与 base 都无捕获，未用投稿秒补早日。v1 已有多任务共享，v2 额外添固定预测器/简单头/最小头对照（图 3、表 III）；只收后者。 |
| #587 | [2304.07880v3](https://arxiv.org/html/2304.07880v3)，07-20 17:34:39Z。与 v2 相比 §5.4/表 4 新加英语基准、反映原语种能力回归但并非逐项下降；v4 的后续版本不借用。 |
| #617 | [2306.06427v2](https://arxiv.org/html/2306.06427v2)，07-20 08:47:14Z。对 v1/v2 19 套可定位表，所有提取行相同；推理示例生成的叙述及引用/致谢修改未见新有界对照或机制，保留原事件，不重复采用。 |
| #677 | [2307.10168v2](https://arxiv.org/html/2307.10168v2)，07-20 02:29:25Z。与 v1 同 46 个正文段；表 1/2 提取行相同，第 3 表差额为标点。不能从叙述改版重收协作机制。 |

**日期隔离（不是作者未读完）。** #239 [RPG](https://arxiv.org/html/2307.10710v1) 和 #326 [MVSSL 熵与重建](https://arxiv.org/html/2307.10907v1) 的同稿原件分别是 [PMLR RPG](https://proceedings.mlr.press/v202/huang23k.html)、[PMLR ER](https://proceedings.mlr.press/v202/rodri-guez-galvez23a.html)，均有 `citation_publication_date=2023/07/03` 且 07-03 出版社卷树保存同篇、指向正式全文。RPG 项目还链接 camera-ready；ER 正式稿已有两个理论成分和 DINO/BYOL 默认点 vs 低 batch/EMA 反差。挂号日期与真实首可取不同；与 #80 用同一证据要求，缺可独立验证的正式正文首公开记录就不计本窗，恢复用可确立该正文日期的同期 PDF、OpenReview 公开版时间或原始站点发布见证。#267 [LTMP](https://arxiv.org/html/2307.10780v1) 的[作者出版页](https://maxim.bonnaerens.com/publication/ltmp/)结构 `datePublished=2023-07-20T00:00:00Z`，并链接 workshop `19pi10cY8x` 与 TMLR `WYKTCKpImz`，但现页改动在 2024；两 OpenReview API 和 PDF 403、两版前窗 CDX 空。v1 表 6 Pixel 7 的 212/107/118 ms 对应 79.8/78.6/76.9%（baseline/LTMP/ToMe），不是同质量加速。待 workshop/期刊早正文或作者原始首次上线记录消解，暂不计本窗。#111 Mask-tuning [匿名 ICLR 原稿](https://openreview.net/pdf?id=ZqvoLWz05jT)有同题同核心 MLM 联合训练的早稿线索，网页遇验证；没有可裁首次公开及与 [v1](https://arxiv.org/abs/2307.10457v1) 的精确新增证据，暂不采，恢复为可验证限窗全文或精确版差。

**代表性排除。** #87 是对固定三类 kernel 的 C/C++ 源片段作提示式辨识，不是替换编译器降低实际执行成本；#107 是读理解数据里的异构图和关系标签任务，未证通用 attention/运行时增量；#117 是一个零样本偏见辨识进行中评估，未给能覆盖同类别偏见的可靠门槛；#119 是已有会议共享任务的结果清单；#125/#335 分别面向财经/中文媒体的语料与模型，首批报告无可分离通用机制。#140 为情感任务加权，#148 有 MLM 目标的同作者路线，但证据口径是固定词表上的二元 SEAT 加特定下游数据，作者明示词表外未处理，不能并作 #111 的泛化证明或改通用训练策略。#146 含两件早稿文本重叠的管理员标注；不因标注推断撤回，框定为具体摄像头–LiDAR 深度传感融合、不支持当前收录主题，也不采用有争议的内容。#65/#70/#177/#259/#265/#269/#282/#357 分别为专门音色、乐谱、绘画、动作数据、岗位抽取、点云分割、创作行为研究、特定音乐生成应用；只读与模型主线相交的题摘，未找到超过该任务条件的需保留判断。#204 科学题型语料指标不扩到暂缓科学应用。#305 FigCaps-HF 有专家标签和真实反馈建模，但 v1 表 4 的多个奖励分别由 ROUGE/BLEU/METEOR 验收，Helpful 奖励在这些指标上低于 Takeaway/Visual；该数字不能当新读者偏好证据，仍限图注任务实例，不把它立作新的 RLHF 机制家族。#615/#624/#626/#639/#657 的现事件限于音乐和声、教育观点、单语种组合语料、单考卷比较、传统 NER 标签粒度；无本项目必要事件信号。#636 的 v3/v4 实取 PDF，重新整理可编配 pattern 的流程而未见可归因的大模型机制或新可比实验。涉及攻击、规避、密码或生物风险的题名只记录为排除，不读方法、样例或实现。

## 声学和统计最后补检

在相同的 eess 97、stat 92 条位置上，补跑 `acoustic / speech / transducer / speaker / uncertainty / calibration / prediction set / overconfidence / OOD / generalization` 同义题名入口；是跨列查漏和确版筛选，不读完各学科全文。取到的补件均有 CS 同 ID，按原主列表/Replace 同家族处理。末位仍为各榜原尾，不使用 Catchup。

| 同一事件位置 | 结项依据 |
| --- | --- |
| CS New #258 / eess Cross #58 | [Vesper 2307.10757v1](https://arxiv.org/html/2307.10757v1)，07-20 10:42:16Z 投稿，2024 IEEE 归档是后续版本。v1 表 II–VII 支持抽层与任务遮蔽的取舍，MELD WA 反退不能由 WF1 抹掉。入选。 |
| CS New #350 / eess Cross #66 | [MASR 2307.10982v1](https://arxiv.org/html/2307.10982v1)，07-20 16:09:57Z，v2 为 9 月。表 1/3 分别核语言识别和纯语音转录，既有训练元数据又有 WER 分项反退。仅采用这些普通语音性能内容。入选。 |
| CS New #363 / stat Cross #50 | [SAM 2307.11007v1](https://arxiv.org/html/2307.11007v1)，07-20 16:34:58Z；v2 不在本窗，后续 NeurIPS 不改日期。§§3–5 表 1 与图 1/4/6 的证明/实际轨迹不能互代；Ch4 已警告参数量尺的“越平越好”不普适，保这篇为两层构造的报告反例。入选。 |
| CS Replace #515 / eess Replace #76 | [2210.11835v2](https://arxiv.org/html/2210.11835v2)，07-20 11:56:40Z；对[上版](https://arxiv.org/html/2210.11835v1)确认 v1 已有自然语音初步实验，v2 §5.2.2 才新增同条件 sentence-level ASR-BLEU 和直接 speech-BLEU 的比较表 2。重要修订入选。 |
| CS Replace #542 / stat Replace #72 | [2212.12658v2](https://arxiv.org/html/2212.12658v2)，07-20 03:00:05Z；v1 附近已有 ECE/TCE，v2 改了这些基线/分数，并加表 V/VI 的 RMSE/NLL 集成对照，不能混版比较分母。重要修订入选。 |
| CS Replace #643 / stat Replace #86 | [2307.02719v3](https://arxiv.org/html/2307.02719v3)，07-20 17:17:54Z；[v2](https://arxiv.org/html/2307.02719v2)已包含等价损失原则。当前 v3 §5.3 图 12–14 新添 30 次拆分的主动/均匀采样，Waveform 近似持平；只采用普通多类数据的对照。重要修订入选。 |
| CS Replace #606 / eess Replace #89 | [AlignAtt v2](https://arxiv.org/html/2305.11408v2) 07-20 00:58:30Z；v1/v2 24 个正文段只有两段的文案调整，指标表和图注未变，既有注意力引导语音翻译不重收。 |
| CS New #284 / eess Cross #62 | [Cross-Corpus Multilingual SER v1](https://arxiv.org/html/2307.10814v1) 的表 2、7–9 已核，四语料压为两个价度后换语料/语言重训评估；未见独立控制录音人口、语种和语料标签互换，更像 Amharic 特定任务的语料实证，不收作基础表征或统一情感机制。 |
| CS New #295 / stat Cross #46 | [Label Calibration v1](https://arxiv.org/html/2307.10842v1) 表 1/2 是实证，但同期榜明示 ICLR 2023 Workshop；精确题名的 OpenReview 搜索只取到前端壳，暂无可裁同稿初公开的版史。隔离日期，得到早公开稿或足以辨认当窗新增实验的原件后重开；不拿接受日当论文日。 |

其他同义命中按题名/范围停止：eess #55 物理粒径计量、#72 结构动力学综述；stat #34 交通跟驰参数标定；#16/#53 的说话人识别/音色模仿不在本窗采用内容，不取技术或样例。没有新增独立 eess/stat 家族需要重复计数；下列 §6 交接以 28 家族为准。

## 作者交接

本轮作者已闭合上述三类公榜的约定主题检查和已知实质版本线索，排除账按领域、早稿、无实质改版、证据边界分层。保留具体日期/机构缺口，不以 65 条机械命中数代替候选数；不保证漏检为零，不扩展到分类其余全文。主稿 28 家族（20 新 + 8 修订），[后批 24 项独立证据回执](FOLLOW_ON_INDEPENDENT.md)的 Thrust 与 Zero-shot ASR 两处修正已并入，[Ch23 已独立 POST](BOOKS_POST_INDEPENDENT.md)；来源、排除及日级 §6 仍交独立复核者。
