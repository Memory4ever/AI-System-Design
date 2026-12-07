# 2025-07-23 BJT：原始入口与机构停点

仅服务 2025-07-24 Daily。执行起始于 2026-11-23 +0800。初批范围和题摘要判见 [CALIBRATION](CALIBRATION.md)。不使用 Catchup，不访问腾讯混元，不用站外替代途径绕过平台验证。

## 已读取的本窗锚点

- **arXiv**：正常定位 [时间帧 20250723123529](https://web.archive.org/web/20250723123529id_/https://arxiv.org/list/cs/new)，Memento 响应 HTTP 200，2,342,385 bytes，SHA-256 `46b90ad6e543c14e03f6ba02d080ad8e69ce868e9d3369f6b44b9609b732b817`，原页 `Wednesday, 23 July 2025`，403 / 54 / 310，767 个唯一 ID。已做 New/Cross 原榜主题点查、四组有界高级补检与 Replacement 具名信号定点核验；独立抽检见 [Hume 日榜回执](REVIEW_HUME.md#日榜覆盖普通分层与高信号2026-11-23-1402-0800)。不是 767 条逐项关闭，也不代表各原类历史切片完整恢复。
- **Meta**：[Engineering 原页](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/)显示 07-22 的页面日级标签；同页头部 `article:published_time=2025-07-22T18:45:16+00:00`，转换到 BJT 为 07-23 02:45:16。`article:modified_time=2025-07-22T18:25:19+00:00` 是独立字段，不拿它定发布日期。先区分已有通用机群探测与本篇训练/推理的应用失效差额，不用现有原页替整个 FAIR 日级目录。
- **Qwen**：只复用[前窗模型 Blog](https://qwenlm.github.io/blog/qwen3-coder/)及 [HF 固定前窗树 `7dd863c…`](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/tree/7dd863cfab5d9e28c4390dc7d8e47cdc7f9fc011)作身份去重。HF [模型提交史](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/commits/main)显示 `de5f0dd4…` 为 07-22 17:23:04Z（07-23 01:23:04 BJT），[树](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/tree/de5f0dd4579a4745aede110c41a4c329a2c00933)新增 `qwen3_xml_tool_parser.py`，`config.json` 和 `generation_config.json` 文件对象变更；实际 JSON 中 `model_type`、`architectures` 改为 Qwen3 MoE，`max_window_layers` 从 28 到 62，且两个配置的 `bos_token_id` 被移除。`8476f526…` 标题称上传 tokenizer 配置，但与前一树的配置文件对象相同，不计新变更；`a08e476e…`（07-22 20:20:05Z / 07-23 04:20:05 BJT）只把 parser 移到 `qwen3coder_tool_parser.py`，blob 仍为 `774f4bbf588d764cd190b4b0ca339b7eefb0daa2`。这些是作者制品库的提交/版本证据，不是宿主合并、部署或首次服务上线时刻；不重收模型，不声称在运行时验证。未下载权重。

## 机构发现与截止口径

- **OpenAI、Anthropic**：实开 [Research](https://openai.com/research/) 与 [Newsroom](https://www.anthropic.com/news)，辅以各官网域限的 07-23 模型/训练/系统和 Agent 主题。当前索引/搜索没有可定窗新正文；不据此否定历史目录未覆盖位置，保留当日索引或具名原件恢复条件。
- **Google**：[Research 2025-07 月档](https://research.google/blog/2025/07/)夹在 07-22 `LSM-2` 与 07-24 移动端联邦适配之间；可见 Blog 切片无 07-23 条。另开 [DeepMind Blog](https://deepmind.google/blog/)与定点域限，未确认具名当天技术正文；Google Publications 学术日期不由 Blog 代替。
- **DeepSeek**：[官方 API 变更](https://api-docs.deepseek.com/updates/)从 05-28 跳到 08-21；原域模型主题已点查、没有额外的具名正信号。只签 API 变更切片，不据此断全部科研。
- **Moonshot、Z.ai**：实开 [Kimi 平台 Blog](https://platform.kimi.com/blog) 与 [Z.ai 上新说明](https://docs.z.ai/release-notes/new-released)并按同窗主题检索。未确认此窗模型机制稿；K2 完整报告的具名时间属于前窗，不能在这里重收。平台当前页不足以签当日发稿史；仍需历史定日入口。
- **Seed**：正常官方英文 [论文 API](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=1&count=20&order_desc=true&page_token=0) / [Blog API](https://seed.bytedance.com/api/get_article_list_v2?locale=en&publish_year=2025&article_type=2&count=20&order_desc=true&page_token=0)，均 `x-tt-locale: US`，各 18 个可见条目、下一游标 20。论文 `PublishDate` 夹点 07-24 / 07-21 未返回 07-23；Blog 夹点 07-24 / 07-22，命中唯一具名 [Seed Prover IMO 发布](https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025)。保留当日比赛公告：Lean 形式验证与多轮搜索是作者概述，正式计分截止与其后继续搜索分开；没有可据此隔离设计和成本的实验条件，不先收作新机制。无论文零命中断言。
- **ERNIE、MiMo**：实开 [ERNIE 历史 Blog 第 2 页](https://ernie.baidu.com/blog/page/2/)及 [MiMo 论文目录](https://mimo.xiaomi.com/papers/)并作日期/主题点查；入口所给可见列表不能作为整个当地日的发布证明。未确认具名设计增量，不把 GitHub 仓库存在、当前 README 或未定日条目当 07-23 发布。
- **MiniMax**：[M1 on Together AI](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai) 官方标 07-23，在主题范围内记录独立托管/可用性事件，不重新归属 M1 模型。首读仅见服务与型号说明，未给新内核、调度或等预算基线，暂不计候选；不代 MiniMax 全量历史技术目录。

## 机构历史复取与停止位置

定位以 2025-07-23 14:00 UTC 为锚。归档定位结果不是已读正文，归档时间不是原材料发布日期。以下是已经执行的新切片，不替代上节的实际入口。

| 子流 | 实际检查 | 结果与边界 |
| --- | --- | --- |
| OpenAI Research | [20250723120453 实际归档原页](https://web.archive.org/web/20250723120453id_/https://openai.com/research/)；解压并解析 `main`，19 个链接、15 个唯一 `/index/` 条目 | 是精选主题首页，15 条中无 07-23 条目；只覆盖这张 07-23 20:04:53 BJT 快照可见栏目，不替代 News/研究发布目录，也不覆盖窗口尾端。缺定日发布目录。 |
| Anthropic Newsroom | closest `20250721211730` 在窗外；另实读同域的 [BFI 合作](https://www.anthropic.com/news/anthropic-partners-with-the-university-of-chicago-s-becker-friedman-institute-on-ai-economic)与 [政策回应](https://www.anthropic.com/news/thoughts-on-america-s-ai-action-plan)，两页原标 07-23 | 前者宣布政策经济学合作、访问与工作坊，后者是政策意见；均未给会改变本项目技术设计的机制或受控对照，按贡献止于来源记录。页面日级标签不是精确 BJT 首时。不以两个具名负样本替整条历史列表。 |
| Meta Research / Google Publications | 分别定位到 `20250721211030`、`20250725114041`，均不在窗 | 本日 FAIR/Google 学术列表仍未恢复；不覆盖所有论文流。Meta 的 Engineering 具名正文已独立定位，Google 月档继续只签 Blog 的夹点。 |
| ERNIE / MiMo-VL / Z.ai 代码 | GitHub 官方 API 以 `2025-07-22T16:00Z` 至 `2025-07-23T15:59:59Z` 查询 `PaddlePaddle/ERNIE:develop`、`XiaomiMiMo/MiMo-VL:main`、`zai-org/GLM-4.5:main` 均得 HTTP 403 rate limit，未返回记录 | 三条代码切片受阻，不写成 0 提交，不换身份或绕验证；可恢复条件是正常 API 返回或已有具名官方固定制品。MiMo 站点首页 locator 指向窗外 `20251217122112`；Z.ai 研究页归档定位未成功。 |
| MiniMax 官方 | [M1 托管发布](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai)已按角色实查；定点核伙伴 [40K](https://www.together.ai/models/minimax-m1-40k) / [80K](https://www.together.ai/models/minimax-m1-80k) 产品卡；技术 Blog 归档 locator 无 closest | 伙伴现卡只能确认两个托管产品身份，不独立给本窗上线时刻或同预算性能对照；不把推理预算标签当可用上下文，也不把托管可用性当 M1 新机制。历史技术目录仍缺。 |

Seed 英文论文/Blog API 两条实际边界沿用上节，不重扫。不做 Moonshot 新一轮追溯，不回审前窗 K2。混元完全停查；未使用 Catchup、未扫描 Weekly。

后续定点：OpenAI [DevDay 预告](https://openai.com/index/announcing-devday-2025/)原标 07-23，实际是注册与未来日程，不是模型或 API 发布；[ChatGPT Release Notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)确有 2025-07-17 与 07-24 相邻日期标题，不用发布笔记这一产品子流代研究全文史。Anthropic [Research](https://www.anthropic.com/research)入口无可直接界定本日的日期列表，保留缺口。Google [Publications](https://research.google/pubs/)可按年、主题浏览，但显示的是出版年与条目，不因 2025 条目存在确定某篇 07-23 首公开；官方域上题名/日期点查未恢复基于所需日的目录。三者不继续按当前首页逐页向过去遍历；仅遇历史官方目录，或具名原件及足以定窗的元数据，重新打开对应子流。

### 最新实际目录裁切

- **ERNIE**：当前 [EN Research](https://ernie.baidu.com/research/)／[ZH Research](https://ernie.baidu.com/zh/research/) 原始 HTML 的 `time[datetime]` 各 19 条，按路径语言前缀归一后日期与条目一一相同；无下一页链接。尾部相邻项为 [FastDeploy 2.0](https://ernie.baidu.com/research/posts/fastdeploy2.0/) 08-14 与 [ERNIE 4.5 开源](https://ernie.baidu.com/research/posts/ernie4.5/) 06-30，其间没有目录日期。本行只关闭可见研究目录而不是整个发布流。旧英文 Blog 的缓存页仍能见同夹点；正常直取旧路由返回站点落地页，不重复声称获取旧档。GitHub 公共时间页未恢复，原 API 403 仍是代码流缺口，不作零提交计数。
- **Z.ai**：实际 [官方 Research page 1](https://www.zhipuai.cn/zh/research?page=1) 15 个带日期卡、最旧 2025-12-09；[page 2](https://www.zhipuai.cn/zh/research?page=2) 18 个累计卡、最旧 2025-12-07，原始分页数据 `hasMore=false`。按站点按钮使用的正常 `page` 路由复取，page 3/4 没把日期向前推进。不能用该目录验证 07-23；历史研究列表或可定窗的固定原件仍缺。展示日期取站点 `createAt`，不充正文首次公开时间；上新页与 GitHub 代码流保持独立，后者公共时间页也未恢复。
- **MiMo**：官网 [papers](https://mimo.xiaomi.com/papers/) 是 8 个文件名的无日期索引；[首页](https://mimo.xiaomi.com/) 可到 MiMo-VL 原件，但可达性不能给本窗发稿日。官方 GitHub 时间页未恢复，保留原 API 限流边界。
- **MiniMax**：[M1 技术研讨会的官方正文](https://www.minimax.io/news/minimax-m1-technical-seminar-2)原标 07-14，内容是同一模型的机制说明，不能移给本窗 07-23 托管。新增切片支持“窗内可用性事件，不是同窗技术首发”，技术 Blog 的历史缺片不变。

## 两个本窗公告的定点判据

- **New #134 数据权重**：[精确 v1](https://arxiv.org/abs/2507.16178v1) 确在本窗官方 New；[ICML poster #46544](https://icml.cc/virtual/2025/poster/46544)已打开，同七位作者、题名、DWM 批内动态权重与双层更新，提供[具名 slides](https://icml.cc/media/icml-2025/Slides/46544.pdf)和原 OpenReview 链接。实际 poster 页无可定早期公开的时间。以本窗起点向前找，两对象的正常归档 locator 分别只返回 `20250814210920`、`20260130055309`，不是原页首发时间。[PMLR 同题](https://proceedings.mlr.press/v267/yu25g.html)的 BibTeX `13–19 Jul` 是会期，`citation_publication_date=2025/10/06` 是正式论文集日期；该 Volume [官方源码仓](https://github.com/mlresearch/v267)亦明记 10-06 出版，原页的对应记录路径为 `_posts/2025-10-06-yu25g.md`，未给窗口前发布实证。[具名 Forum](https://openreview.net/forum?id=3C1s1aEICC)需验证、不绕。肯定本窗 arXiv 公告，既不提前归 ICML 会期，也不据当前可见性断定首公开就在本窗；拟入可迁移的训练样本权重机制，但目前保留具名日期缺口，不入排、不计数。仅由同核心可公开正文的定日记录（含有时序约束的公开档或可读历史论坛）解除。
- **New #385 冷却**：[精确 v1 §§IV–VI](https://arxiv.org/html/2507.16781v1) §IV 两节点均 8×H100 80 GB，液冷 EPYC 9474F、风冷 9534。Table I 的同 Mistral-7B-v0.3 作业，液/风分别 2702.03/2721.13 秒，八卡平均总功率 3503/3658 W、节点 5051/6135 W；不是同一物理节点切换冷却。§V-A 的 GPU Burn 是 52.9–54.6/45.2–46.8 TFLOPs/GPU，不可替表中训练，也没有 serving。§VI 还明列组件分表不足及单节点外推限制。拟作为「压力测试不能代同任务；同任务同时报 GPU 与节点功率」的反差样本送校准，不是液冷单因果、机房总能耗或跨机群保证。无全厂计量、相同节点/功率策略交叉对照，不对节能归因。

## 具名 Replacement 的必要对照

只读原榜有具体差异信号的三个定点，未要求遍历 310 个 Replacement 或历史全版本。因 #730 的比较结论有变动，局部加深并送独核；下面先记录作者判断，不预签。

| 原榜位置 / 版本 | 必要差异与处置 |
| --- | --- |
| #663 Gemini 2.5 · [v3](https://arxiv.org/html/2507.06261v3) → [v4](https://arxiv.org/html/2507.06261v4) | 两版所抽取 8 个主章／27 子章／31 captions 一致；181 个正文直接段均有对应，唯一文本变化在贡献者段。137 表行、70 个数学替代文本、98 条文献逐项一致。不收该次非技术修订；断言仅限检查对象，不说图二进制、附带制品或模型行为相同。 |
| #696 物理模型与 Transformer · [v1](https://arxiv.org/html/2507.13354v1) → [v2](https://arxiv.org/html/2507.13354v2) | 依原榜新增参考说明定点比对；两版参考条目 14→17，附录公式有改写。所核主命题仍是以量子形式表达 Transformer 的构成，版本未给实测硬件执行、资源或训练代价对照。依项目范围不收，不复核整组推导或从无表格推无重要理论内容。 |
| #730 GUI-G² · [v1](https://arxiv.org/html/2507.15846v1) → [v2](https://arxiv.org/html/2507.15846v2) | Table 1 给 GUI-G1-3B 的 ScreenSpot **v1** 三列补数：Mobile/Text 98.6、Mobile/Icon 85.8、Desktop/Text 96.4。与本文 7B 的 96.7/90.8/95.9 比，基线在第一、第三格领先，第二格仍低；SSv1 平均 90.3 对 92.0 均未变，SSv2 的基线还是空值。三数早已在 [GUI-G1 v1 Table 4](https://arxiv.org/html/2505.15810v1)公开，不是本窗新实验。50 对正文直接段、79 数学字段、51 文献一致，108 个表行中只该行文本变动。独立核准作为重要比较补正（不重复评分），只收分栏边界，不推广到整模型优劣或 Books。 |

独立后批回执后，#730 按不重复评分的重要修订登记，[与 GUI-G1 源表的必要对照](TAIL_EVIDENCE.md#730--gui-g²-重要比较补正)已由 Hume 确认。**#663** 作者的 238 对 section 文本（含内嵌段）以及 Hume 的 239 对含摘要段，只出现贡献者一段变化；137 表行、98 条文献一致。签非技术修订排除，不对图、附件或模型行为作同一性结论。**#696** 不只参考条目 14→17：附录的 `E_Φ` 输入系数改按长度显式求和；两版仍以给定 attention/FFN 的量子操作存在性及同类完全正扩张为核心。Hume 定点签项目范围排除：该差异不提供硬件、复杂度或训练/推理代价的选择证据，不签公式同一或数学证明正确。

[Hume 原榜具名纠错与资格复核](REVIEW_HUME.md)：#521 [2410.14003 v2](https://arxiv.org/html/2410.14003v2) Fig. 11 把两 bank／四 bank 改为等总容量，Disparity 四 bank 的两种 slowdown 由 v1 的 2.33／1.38 改为 1.85／1.28，各相对相应版本无监管基线。属真实实验口径纠正，仅 BOOM CPU 的传统视觉/编译及通用 SPEC，对本项目 LLM GPU 执行不构成差额，按范围排除。#637 `2506.12490` 的组合半 bandit Lemma 10、#741 `2408.04607` 的相关样本 ridge 陈述、#746 `2501.00171` 的函数域纠错，按纠错涉及命题与项目范围关闭，不查看全部证明。#655 [2507.02903v2](https://arxiv.org/abs/2507.02903v2)、#681 [2507.09958v4](https://arxiv.org/abs/2507.09958v4) 为原榜作者撤回，Hume 已核对应官方状态，资格排除、不读旧版、不评分、不进 Books；与普通项分账。

## 主题补检的实际停止位置

正常 [arXiv 高级检索](https://arxiv.org/search/advanced) 使用 CS 含 cross-list、原始提交日 `submitted_date_first` 2025-07-21 至 07-22，标题字段首项 AND、后续 OR、`-announced_date_first`，每页 50。日期只用于发现；与上述公告去重对账。均到第一页末，无下一页；按每个结果项唯一摘要链接计数，PDF/HTML 等重复链接不计。

| 组 | 标题查询 | 返回 / 原榜交集 |
| --- | --- | --- |
| 推理与显存 | `KV cache`、`GPU memory`、`speculative decoding`、`inference scheduling` | 0 / 0；根本没找回 #182，不能用空查询取代原榜 |
| 训练与概率 | `data weighting`、`off-policy`、`reward modeling`、`adapter merging` | 4 / 1（Replacement #730/2507.15846v2） |
| 多模态 | `vision-language-action`、`world model`、`visual planning` | 3 / 1（New #145/2507.16200） |
| Agent 评价 | `agentic search`、`tool calling`、`long context benchmark` | 2 / 0；不以此否定 #17/#367 |

高级补检命中的 #730 已在上节按精确版本局部加深，不把命中数当覆盖结论。

新一轮原榜标题主题补检用输入/输出词表与解码、模型量化、GPU kernel/accelerator、Agent 工具与 RAG、视觉鲁棒/多语评价做线索，并读 [分层样本与新增提议](SCREENING.md)。没有把防护边界线索混入普通排除，也没有用分类或词命中作决定。5 个提议和普通 8 个样本分开，提议后续的证据与处置另见 [后批记录](TAIL_EVIDENCE.md)。

## 日级外部保留

按 [Hume 独立来源复核](REVIEW_HUME.md#机构覆盖与日级停点2026-11-23-1406-0800)合并，以下只关闭当前执行边界，不把保留部分写成完整覆盖、无命中、候选或 Books 证据。

| 子流 | 已取得的直接记录 | 定点重开条件 |
| --- | --- | --- |
| OpenAI Research | 除作者 20:04 BJT 精选页，Hume 正常读到 [当日 12:06:04Z Research Index](https://web.archive.org/web/20250723120604id_/https://openai.com/research/index/)，HTTP 200、解压后 257,647 bytes，9 个可见时间字段、最新 07-22。DevDay 告知注册，不算技术正文。 | 可定窗的官方后半窗/子目录，或具体的同日研究正文；首页时刻不覆盖窗口尾部。 |
| Anthropic Research | [当日 04:41:56Z 归档定位](https://web.archive.org/web/20250723044156id_/https://www.anthropic.com/research)实访 Timeout，标准 web 未取回；BFI、政策两份原件各有真实排除理由。 | 该时段可读 Research 快照或可对齐的具名官方正文；不重复试超时入口、不换路绕验证。 |
| Google Publications／Meta FAIR | Google Blog 的 07-22/24 夹点独立确认；历史 Publications 和 FAIR 定位落窗外。Meta Engineering 具名稿已证，非整个 FAIR。 | 07-23 的学术/FAIR 官方日期目录或具名材料的日期及必要原件；不以 Blog 或 Engineering 补两条流。 |
| Moonshot｜MiniMax | Kimi 正常历史定位只得 2026-03-30；K2 不是本窗新候选。MiniMax [News 19:42:41Z](https://web.archive.org/web/20250723194241id_/https://www.minimax.io/news)实取窗后 HTTP 200，但只是无文章日期/链接的目录壳；窗内 Together 托管公告已核。 | Kimi/MiniMax 各自可定窗的历史技术目录或具名官方原件；托管产品页不代技术流。 |
| ERNIE／MiMo／Z.ai 代码，MiMo／Z.ai 历史目录 | 中英 ERNIE 研究目录独立核实；MiMo 无日期索引与 Z.ai 到页末的截断目录不包目标日。三条代码 API 403，不计零提交。 | 正常返回能定窗的官方时间流或官方固定制品；不由其他研究目录填补代码流，不改变权限绕限流。 |
| #134 同核心早期正文 | 本窗 arXiv New、ICML/PMLR 同核心；OpenReview 遇验证即停，会议与出版日期分开。 | 仅在正常取得可读且可定日的早期公开正文或论坛原档时重开；暂不算候选或普通排除。 |
| 腾讯混元 | 用户明确停查，零请求，无站外替代。 | 不主动重开。 |
