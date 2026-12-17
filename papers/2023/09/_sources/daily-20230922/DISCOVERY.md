# 2023-09-22 Daily：来源与作者侧交接

2026-12-16T11:10:53+08:00；本窗为 2023-09-21 北京时间。没有更改 Books、状态或索引。

## 已执行入口与时区发证

- Atom 提交查询 `submittedDate:[202309191800 TO 202309201800]`，cs.CL/LG/AI/DC/CV/AR/PL/IR/RO，题名 transformer / diffusion / inference / retrieval / multimodal / agent / training，另含全字段 "language model"；150 上限内读取 76 / 76。提交窗仅供发现，不替代公开窗。上海时区归属使用可核验公开/登记字段。
- [09-23 时点 arXiv cs 原榜](https://web.archive.org/web/20230923124230id_/https://arxiv.org/list/cs/new)及近邻 cs/CL/LG recent 的首栏都是 Fri, 22 Sep 23；不能替 09-21 三栏。各条 DOI 找齐也不能证明无遗漏。
- OpenAI [同期帖子](https://community.openai.com/t/dall-e-3-announcement-coming-soon/385170)嵌入[作者原帖](https://twitter.com/OpenAI/status/1704545442749628695)：雪花 ID 还原 2023-09-20T17:17:57.131Z，即北京时间 09-21 01:17:57.131；同期帖子首帖约 17:30Z，作为旁证。只采用“预告后续在 ChatGPT 等提供并协作撰写提示词”的范围，不取现存官网追加的正式可用性或后出的论文。
- 其余国内入口参见报告 §2；项目公开日、当前目录与具名资产不是同期日报，未把“暂未取得”写成无发布。腾讯混元按暂停未访问。未用 Catchup。
- DeepMind 刊目定点：Tracr 的 [1 月 v1](https://arxiv.org/abs/2301.05062v1)已公开核心编译机制；不把 9 月目录更新当首篇。[Self-Predictive Universal AI](https://deepmind.google/research/publications/34416/)有 09-21 机构日期，取到[会议信息及正文](https://proceedings.neurips.cc/paper_files/paper/2023/file/56a225639da77e8f7c0409f6d5ba996b-Paper-Conference.pdf)，未取得与 09-21 公开绑定的精确正文。按机构刊目线索保存，若有同期发布页或归档正文才重开。

## 确版日期交叉核验

原件为报告所列 v1；[DataCite 记录入口示例](https://api.datacite.org/dois/10.48550/arXiv.2309.11495)，登记方 `arxiv.content`、状态 `findable`。以下为精确提交 / 登记 UTC。[官方时程](https://info.arxiv.org/help/availability.html)给出的最早可能公告界为 09-21 00:00Z（纽约 09-20 20:00 EDT），不是实际发布时间，也不补全原公榜：

| v1 | 提交 UTC | DOI registered UTC | 处理 |
| --- | --- | --- | --- |
| 2309.11495 | 09-20 17:50:55 | 09-21 01:24:14 | CoVe，送审 |
| 2309.11235 | 09-20 11:54:40 | 09-21 01:18:11 | OpenChat，送审 |
| 2309.11499 | 09-20 17:58:05 | 09-21 01:24:19 | DreamLLM，送审 |
| 2309.11419 | 09-20 15:50:08 | 09-21 01:22:27 | Kosmos-2.5，送审 |
| 2309.11497 | 09-20 17:56:18 | 09-21 01:24:16 | FreeU，送审 |
| 2309.11197 | 09-20 10:31:17 | 09-21 01:17:18 | Languini，送审 |
| 2309.10952 | 09-19 22:32:56 | 09-21 01:11:38 | LMDX，送审 |
| 2309.13075 | 09-20 15:59:54 | 09-26 02:07:28 | SCREWS；字段分歧，不按当前证据入窗 |
| 2309.11531 | 09-20 10:50:28 | 09-22 01:17:25 | EPTQ；原字段不决定日期，后核 Fri, 22 Sep 原榜 New #16，确定在本窗之外。 |

恢复只看本窗：优先找原公榜栏及同期机构目录；若靠历史存档恢复，核页面显示日和分栏实际数量，不使用 URL 捕获日作为稿件发布日期。

## 非作者核对后的增量

- 精确日参数 [09-20 16Z,09-21 16Z) 的 Qwen main、Qwen-VL master、Moonshot 官网页仓 master、ChatGLM2 main、ERNIE release/v1.5 均返回有效空、无续页。同期 CDX（`from=20230921&to=20230922`、status=200）的 DeepSeek、Kimi、智谱 Research、Seed Research、文心 Blog、MiniMax 英文 Blog、CS 总榜、CL 与 LG 均为空。Seed 论文目录实取 11/11，无续页，日界附近 09-09/10-20。
- Google Research Publications 的 CDX 找到 [20230922124758 捕获](https://web.archive.org/web/20230922124758id_/https://research.google/pubs/)，回放 75,164 bytes，页面为 Publications，未见目标日结果或上述具名正文；不能用存档日期当列表覆盖。DeepMind 09-21 的 [Self-Predictive Universal AI 刊目](https://deepmind.google/research/publications/34416/)可确认同名理论条目的官方日标；只保留发现依据，不把理论模型论证写成当日实装或现有 LLM 可直接迁移的系统结果。SCREWS 的 [作者镜像](https://www.cs.jhu.edu/~jason/papers/shridhar%2Bal.arxiv23.pdf)是带 arXiv v1 页眉 PDF，不给独立早期公开时钟。
- 窗前 OpenChat [确版 README](https://github.com/imoneoi/openchat/blob/9e3293deef01c5dedd11d7c12c4e4dd686dcd720/README.md)有条件加权与早期 demo，FreeU [确版 README](https://github.com/ChenyangSi/FreeU/blob/7102b6a5444b24e0640fe32d001b85fbf6095598/README.md)有 teaser 和同名演示，两者都不把 Git 时钟作公开日期；本日只采 §4 的论文技术差额。
- Languini v1 的参考硬件吞吐先测，再据预算折算 token；LMDX 的解码验证在 §2.7，不是 §3.1。两处更正由续跑作者写入，独立回执仍只覆盖旧稿。

## 09-21 窄补检与送审

2026-12-16T15:24:58+08:00；UTC 半开窗 `[09-20T16:00Z,09-21T16:00Z)`。仅为本窗作者侧补证，未以其它日记录代替。

- [HF 当日推荐](https://huggingface.co/papers?date=2023-09-21)实读一页到 Previous/Next，共 9 条：10952、11497、11499、11419、11495、11197 已在日报；10917 和 11500 转确版审阅；[11009 CoDyNeRF](https://arxiv.org/abs/2309.11009v1)在完整题摘里用 3DMM 法线先验与姿态/表情条件处理单主体肖像受光变化，未改变基础模型训练或多场景世界状态契约。v2 提交时点不是另一场公开，不以近邻推荐计候选。
- [DataCite 当窗登记查询](https://api.datacite.org/dois?prefix=10.48550&query=registered%3A%5B2023-09-20T16%3A00%3A00Z%20TO%202023-09-21T16%3A00%3A00Z%7D&page%5Bsize%5D=1000)单页 684/684 个唯一 DOI，只回取这两篇和代表排除的 11009；不以宽页结果当初筛或源覆盖。11009 v1 提交 `09-20 02:24:40Z`、registered `09-21 01:12:57Z`，按范围排除。下表两项的公告最早界均为 `09-21 00:00Z`；精确 DOI 的 arxiv.content/findable 登记上界仍在北京 09-21。

| 具名原件 | v1 提交 UTC | DOI registered UTC |
| --- | --- | --- |
| [10917 v1](https://arxiv.org/abs/2309.10917v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.10917) | 09-19 20:28:57Z | 09-21 01:10:49Z |
| [11500 v1](https://arxiv.org/abs/2309.11500v1) / [DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.11500) | 09-20 17:59:32Z | 09-21 01:24:21Z |

- [Meta 联署的 10917 原件](https://arxiv.org/html/2309.10917v1)可确认附属关系，[后续 ICASSP 会议信息](https://cmsworkshops.com/ICASSP2024/view_paper.php?PaperNum=8872)仅用于识别同家族，不以会议日期改写 arXiv v1。Google Research/Cloud 的 LMDX 联署见 [10952 v1 首页](https://arxiv.org/html/2309.10952v1)，与同一家族合并，不把 Google 月档缺项写成零。百度 [ERNIE develop 目标分支](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-20T16%3A00%3A00Z&until=2023-09-21T16%3A00%3A00Z)实读网页内的 `commitGroups=[]`、`hasNextPage=false`，不替代技术博客。
- Google [Self-Predictive 的官方刊目](https://deepmind.google/research/publications/34416/)标 09-21，外链同一 [NeurIPS 理论稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/56a225639da77e8f7c0409f6d5ba996b-Paper-Conference.pdf)。对读 §3 的理论动作过程及有限近似示例，不是现有 LLM 自反思或实装结果；[OpenReview 网页](https://openreview.net/forum?id=psXVkKO9No)及 [notes API](https://api2.openreview.net/notes?id=psXVkKO9No)只到访问挑战，未拿到正文绑定的公开时钟。不以跨日的会议版假定 09-21 公开值。
- 原榜近邻再核：09-23 保存的 cs/new 实际三个 h3 都标 Fri 22 Sep，不是仅因第一页判断。cs/recent 参数化历史 CDX 查询超时，不能作空结果。[SCREWS 的 SciRate 作者记录](https://scirate.com/search?q=au%3AShridhar+in%3Acs)标 09-26，[HF 具名页](https://huggingface.co/papers/2309.13075)的推荐提交也在 09-26，二者不用于截窄官方公告区间。0926 的 cs.AI/new Availability 最近只回 10-10 捕获，作者代码仓 API 限流；无同批官方记录，SCREWS 仍隔离，不计零；等当批榜/邮件或确版历史公开链才复开它。
- FreeU 早期 `7102b6a` [raw README](https://raw.githubusercontent.com/ChenyangSi/FreeU/7102b6a5444b24e0640fe32d001b85fbf6095598/README.md)能读到 teaser 和未训练的作者声明，不能由提交时钟直接证明公开，也不能把它当 v1 的分路消融。核到确版方法在 §2.3，图 15 消融在 §3.5，旧 §4 段的文内定位应更正。
