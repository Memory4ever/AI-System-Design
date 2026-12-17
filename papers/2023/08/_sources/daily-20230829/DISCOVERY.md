# 2023-08-29 Daily：来源与筛选

北京来源日 08-28；UTC [2023-08-27 16:00, 2023-08-28 16:00)，美东正常周日 20:00 换算北京 08-28 08:00。本对话只写本日记录；混元暂停，不用 Catchup。

## arXiv 登记与主题筛选

- [DataCite 原始查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-08-27T16%3A00%3A00Z%20TO%202023-08-28T15%3A59%3A59Z%5D&page%5Bsize%5D=1000)为 551/551，ID 2308.12971–2308.13521，均 findable，实际登记在 08-28 01:01:25–01:14:22Z。按十二分类成员、标题和摘要中语言模型、低比特、LoRA、稀疏/推理、视频/表示、代理与评测等同义词定位 56 条初筛线索，按 ID 去重。CL 31、CV 74、LG 66、DC 5、AR 3 是重叠的原始分类人数，不相加作候选数。
- Wayback exact CDX 对 arxiv.org/list 的十二分类 new 及 CS New/Recent、CL/CV Recent，过滤 200，UTC 20230827160000..20230828155959，均回空。扩大 CS 查询回到 09-01 的抓取，不能以未来榜代本窗。独立复核修正聚合器偏移：[标 Mon 28 Aug 的 CL 切片](https://www.sciencecast.org/digest_issues/3044)的 17 个 ID 落在下一常规批号段 `2308.14306–2308.14683`，不能补本日；[相邻 Fri 25 Aug 切片](https://www.sciencecast.org/digest_issues/3013)实取 15 项 `2308.13191–2308.13517`，覆盖已定日本窗的 Do-Not-Answer，才作为本窗的主题补查线索。两者都不是完整分类原榜。登记查询也不能重建当时的 Cross/Replacement。
- 窄主题续查见[具名处置](#更正批次后的具名处置)；不将辅助摘要的其他主题标题补成待审全量。
- 具名 v1 的 UTC (Submitted, registered)：OmniQuant 2308.13137 (08-25 02:28:35, 08-28 01:05:21)；A2Q 2308.13504 (08-25 17:28:58, 08-28 01:13:58)；Eventful 2308.13494 (08-25 17:10:12, 08-28 01:13:44)；Laplace-LoRA 2308.13111 (08-24 23:06:21, 08-28 01:04:44)；LDIFS 2308.13320 (08-25 11:49:51, 08-28 01:09:39)；Causal Parrots 2308.13067 (08-24 20:23:13, 08-28 01:03:41)。均处美东周四 14:00 至周五 14:00 提交批；日历下界与 DOI 可检索登记上界落同一北京日，不将登记称作实际公告瞬时。
- 代表性排除：2308.13032 是金融新闻场景应用，不将场景分数推训练机制；2308.13149 的科学专项评测非本项目范围；2308.13142 为扩散综述，不新增可核机制。
- [Nougat `.13418`](https://api.datacite.org/dois/10.48550/arXiv.2308.13418) v1 `(08-25 15:03:36Z,08-28 01:11:56Z)`。[small/base 制品](https://github.com/facebookresearch/nougat/releases) 08-22 13:21:34/13:21:18Z，[PyPI 0.1.0](https://pypi.org/pypi/nougat-ocr/0.1.0/json) 08-22 13:37:20Z，固定标签 README 已列数学/表格，`model.py` 已有双层方差停机，[08-28 作者提交](https://github.com/facebookresearch/nougat/commit/ed8ca78bfa34968615698a6fc33654d62d2c03bc) 08:09:24Z 才替换论文占位链接。已知早期代码/制品不重收，仅收 v1 对照与失败条件。
- [Do-Not-Answer `.13387`](https://api.datacite.org/dois/10.48550/arXiv.2308.13387) v1 `(08-25 14:02:12Z,08-28 01:11:13Z)`。Git 提交 `463d343` 08-26 13:43:23Z 已有数据/代码树，不证明主机当时已向公众开放或找到同贡献完整论文；[HF dataset](https://huggingface.co/api/datasets/LibrAI/do-not-answer) `createdAt=08-28 17:37:24Z` 是隔北京日的托管仓事件。只收本日 v1 评测协议与单侧分母反证，无风险样本或工具复现。
- [澄清问题 `.13507`](https://api.datacite.org/dois/10.48550/arXiv.2308.13507) v1 `(08-25 17:33:05Z,08-28 01:14:02Z)`。其 [PDF §3 Fig.2/Table 1、§5](https://arxiv.org/pdf/2308.13507v1) 是探索性工作流及一题展示，无无澄清对照、生成代码测试、置信校准或人机回合成本消融，故不以标题主张准入。三笔 DOI 均为 `arxiv.content` 的 `findable`，正常公告下界和登记上界均北京 08-28。

## 机构和模型资产

- OpenAI RSS 解析 1470 条，08-28 15:00+08 为 Enterprise，08-31 教育说明在窗外。Google 的当天 RO-ViT 文章复述五月 [arXiv v1](https://arxiv.org/abs/2305.07011v1)和六月会议的裁剪位置编码与对比目标，不重列；不同稿件的 APr 不合并。
- Qwen 两支当日确版 raw tokenizer 文件与各自上一 main 提交对照，仅删 pyplot 导入、在绘图辅助函数改 PIL 打开并转 RGB 再交 NumPy。06:17:46Z 的 Chat ef917c89 与 06:18:42Z 的 base a09908e9 不改核心 tokenizer；18:12Z 后三项后续提交属于下一北京日。
- [MagicEdit 的 Pages 部署列表](https://api.github.com/repos/magic-edit/magic-edit.github.io/deployments?environment=github-pages)显示 08-28 06:47:32Z 创建部署，固定 [7d23d29a 的 index.html](https://raw.githubusercontent.com/magic-edit/magic-edit.github.io/7d23d29af50946f053479975b8f74800347d4b30/index.html)已有内容、运动与风格解耦及编辑演示；08-23 的 c2ad3f5c 固定文件就已有该摘要与多种演示，故 08-28 不是源码初版。[08-28 部署状态](https://api.github.com/repos/magic-edit/magic-edit.github.io/deployments/1046951039/statuses)只剩 08-29 04:25:46Z 的 `inactive`，更早方法页部署也是如此；Actions 同期为空，公开 Pages Builds REST 为 404。不能把部署创建或失效时刻当成功公开时刻。08-29 12:24:42+08 补了 arXiv 链接，exact CDX 最早 [08-29 16:14:59Z](https://web.archive.org/web/20230829161459id_/https://magic-edit.github.io/)属北京 08-30。[v1 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2308.14749)提交 08-28 17:56:22Z、登记 08-29 02:27:01Z，均属北京 08-29。保留 08-28 Seed 目录线索，但不提前归论文或改既有候选日期；只在能锁定方法页公开时刻的部署记录/存档到达时重开。
- Seed 2023 接口论文 11/11、博客 0/0，均无下一页；近窗项只有 MagicEdit。Meta 出版第 24 页的相邻标日 08-25、08-30；北京 08-08 的 Anthropic 说明不在窗。DeepSeek 可见最早资产 10 月，Kimi 可见末项 2024-05-29；不以现代目录声称历史零命中。
- 对 Anthropic Research/Alignment、DeepSeek 首页、Kimi Blog、Z.ai Research、ERNIE 官网博客、MiniMax Blog、Seed Research 独立查询 exact CDX（08-25 至 08-31 UTC、HTTP 200），八个入口均回空，只是原档缺口。Kimi GitHub 组织的 2023-03 记录是 `.github` 与组织站仓库创建，不能作研究发布；可见技术仓 Cookbook 从 11 月起。GLM-6B-32K 长上下文制品的临近修订在 08-03 12:48Z 与 10-12，不能排除其他研究入口。Seed Blog 2024 同接口能取正样本，2023 空切片不扩张成全站零发布。

## 更正批次后的具名处置

以下由本续跑会话执笔，不计独立回执。七个同 DOI 的 `arxiv.content` / `findable` 字段已逐个重取；`Submitted v1` 均在 `08-25` UTC，登记均在 `08-28` UTC，名义下界与登记上界同北京日。确认的是 arXiv 事件，不重分已有候选日期，也不把早稿删除。

| arXiv v1 | UTC 提交 / UTC 注册 | 本窗处置 |
| --- | --- | --- |
| [2308.13191](https://arxiv.org/html/2308.13191v1) | 05:52:05 / 01:06:36 | 入：§3 Eq.(5)、选择器及 GovReport 表 4 的分组件差额；不采全局输入通用线性成本。 |
| [2308.13198](https://arxiv.org/pdf/2308.13198v1) | 06:26:05 / 01:06:46 | 入：§3 表 1–2 的输出敏感性与跨语反例；作者的 SR 不能当准确率。 |
| [2308.13259](https://arxiv.org/html/2308.13259v1) | 09:23:55 / 01:08:13 | 入：表 2、Fig.5–6 记录外证纠错也能改坏，不能升级为真值 verifier。 |
| [2308.13399](https://arxiv.org/pdf/2308.13399v1) | 14:23:40 / 01:11:30 | 不入：作者与仓库指向 [ICML 2023 workshop](https://openreview.net/forum?id=WCTtOfIhsJ)的同名方案；现有 v1 §2–3 的条件熵、侧信息与词组指标未定位到八月独有的可采用差额。OpenReview 两代 API 均拒绝、网页挑战，不能断言两个 PDF 逐字相同；有早稿正文或可核作者 delta 才重看此事件。 |
| [2308.13449](https://arxiv.org/html/2308.13449v1) | 15:51:15 / 01:12:40 | 不入：只核题摘及 §5–6 的测量边界，有限基座/训练人口与任务分数未配平安全维度，不能把分差归因为广义对齐成本。不提取防护削弱操作或可复现实验。 |
| [2308.13506](https://arxiv.org/pdf/2308.13506v1) | 17:31:46 / 01:14:00 | 入：§3、§6.1、§7 和 Limitations 的评分人口边界；不采用自然段落等价结论。 |
| [2308.13517](https://arxiv.org/abs/2308.13517v1) | 17:51:23 / 01:14:16 | 不入：同作者 [ACL Anthology 的 08-20 workshop 原件](https://aclanthology.org/2023.finnlp-1.2/)已有意图分类任务、合成增广及分割；本事件未见新系统设计。 |

后续独立核验：论坛页仍有人机验证；但 [EntropyRank workshop 的出版社托管 PDF](https://openreview.net/pdf?id=WCTtOfIhsJ#page=4)已可读。其 §3 和 Table 1 与 [arXiv v1](https://arxiv.org/pdf/2308.13399v1#page=4)都给条件熵/side information 的动机、同一 Inspec/SE-2010/SE-2017 比较和 SE-2010 长文本劣侧。对采用命题已足以证同一技术而不重列；不声称整份逐字相同，也不重分候选日期。

## 最后一批主题补检

原 DataCite 独立复取 551/551、1 页、551 个唯一且 `findable` 的 arXiv DOI，最先及最后仍为 01:01:25Z 和 01:14:22Z。补看原名义主题切片中尚未落理由的读出、动作与训练/推理边界题名；不是重读 551 条。两条新增 [PVIT v1](https://arxiv.org/abs/2308.13437v1) 08-25 15:33:47Z 提交、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.13437) 08-28 01:12:22Z；[QD v1](https://arxiv.org/abs/2308.13278v1) 08-25 10:00:06Z 提交、[登记](https://api.datacite.org/dois/10.48550/arXiv.2308.13278) 08-28 01:08:40Z。名义下界 08-28 00:00Z，均不跨本窗；实体、v1 和贡献仍须不同复核者核，不改已有候选日期。

- [.13467 v1](https://arxiv.org/html/2308.13467v1) §§2–3 是 GLUE 分类的知识图谱与冻结表示集成，不是生成策略后训练，未改变生成模型奖励与服务质量边界；[.13207 v1](https://arxiv.org/abs/2308.13207v1) 是 LM-KBC 上直接组合已知 LoRA 和 DPR，无不同检索和训练预算下的新增机制；[.13331 v1](https://arxiv.org/pdf/2308.13331v1#page=3) 明确采用先前 Model Soups 平均训练后权重，新应用为指定分割骨干的 encoder 权重配方，不当作基础模型合并协议。 [.13354 v1](https://arxiv.org/html/2308.13354v1#S4) 的 CodeBERT 相似性与跨论文性能只比较相关性，缺相同预算实证改变语言配比；不当作选择训练语言的因果依据。上述不以弱分数或指定模型名直接代范围与增量证据。

## 独立来源与排除核对

- 主线程复取首段 DataCite 请求，确认 551 个唯一 `findable` DOI，均属 `arxiv.content`，单页无续；对读两个 ScienceCast 切片，不能以标 `Mon 28` 的下一批补覆盖。本轮代表排除还复核 .13399 的旧 workshop 表 1、.13517 的 ACL 旧版和 .13507 的有限单题对照，只用来校准归属和门槛，不代逐项审阅。
- Seed 接口以 `x-tt-locale: US` 取 2023 数据，论文 11 项，博客 0 项，均无续页。MagicEdit 的当日部署记录未给成功态，当日页面正文与部署绑定仍缺；补取最近回放遭 403，历史原件已知的抓取时刻在窗外。二者都不能把 08-28 站点存在当已证，也不能据此断言没有页面。
- Avicenna 独立复取两条新增 v1 与登记，覆核 PVIT、QD 的本窗归属与区分边界，并查出 [Falcon `.13189`](https://api.datacite.org/dois/10.48550/arXiv.2308.13189) 的端到端对照并非孤立算子。该指定 v1 UTC 提交 `08-25 05:48:33Z`，登记 `08-28 01:06:34Z`；与常规公告下界 `08-28 00:00Z` 同落本窗。采用的是 arXiv v1，不移动已有候选日期。
