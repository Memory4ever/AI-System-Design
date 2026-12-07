# 2024-11-05 Daily：原始发现记录

- 本窗：北京时间 `2024-11-04`；UTC `[2024-11-03T16:00:00Z, 2024-11-04T16:00:00Z)`。本轮实查 2026-12-02T17:39:11+08:00～2026-12-02T18:02:05+08:00。
- 不使用 Catchup、不接续 Weekly、不浏览暂停材料。不把上传、索引、展会讲解和实际公开正文当同一事件。

## arXiv 列表与检索范围

[当年适用官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md)安排美国东部 11-03 周日 20:00 EST → 北京 11-04 09:00，下一常规批次在北京 11-05 09:00。复核两份官方列表的精确历史响应：

| 原件（UTC capture） | 正常解压实页 | 页头与停止位置 |
| --- | --- | --- |
| [20241104010524](https://web.archive.org/web/20241104010524id_/https://arxiv.org/list/cs/new) | HTTP 200，2,730,660 bytes | Friday, 1 November 2024；旧批次，正文不作本窗材料 |
| [20241104031651](https://web.archive.org/web/20241104031651id_/https://arxiv.org/list/cs/new) | HTTP 200，2,132,839 bytes，含闭合 `</html>` | Monday, 4 November 2024；新稿 372/372、跨列 59/59、修订 290/290 |

先以日源规定的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` primary/cross subject 过滤，再用模型/训练（LLM, Transformer, optimization, representation, PEFT, generative, reward, data）、推理/系统（GPU, communication, MoE, cache, serving, throughput, compiler, kernel）、多模态/具身（VLM, world model, vision/language/action）、评测/检索/Agent（evaluation, grounding, retrieval, tools, planner）筛标题及含明确主线语义的摘要。历史长列表只作为查漏，不把整批变成逐项全文队列。按 arXiv ID 消重；new 与 cross 先核是否同日公告，replacement 核重要变化而非参考旧版本数量。暂停或潜在危险应用不展开；过滤词仅用于发现线索。

宽列表包含完整 721 条三类原始记录（不是当日独立新论文数），初步主题词线索分别 133、18、139（未做逐项人工贡献筛选；含显然范围外项；不是候选数）。后缀线索至当批完整底部，无额外分页。逐项已决或待审见下。

## 派生/同族时间边界

- **PARTNR**：11-04 arXiv 版本 [2411.00081v1](https://arxiv.org/abs/2411.00081v1) 是本批公告，v1 交稿于 10-31 17:53:12 UTC。[Meta 10-31 官宣](https://ai.meta.com/blog/fair-robotics-open-source/)已链接同名论文、项目和代码，披露任务量、部署环境、受限研究目的与多轴评估；[同名论文发布页的 11-03 06:02:38 UTC 实页](https://web.archive.org/web/20241103060238id_/https://ai.meta.com/research/publications/partnr-a-benchmark-for-planning-and-reasoning-in-embodied-multi-agent-tasks/)带 `October 31, 2024` 发布字段与 PDF 地址。同版签名 PDF URL 当前返回 403，未做逐字同一认证。具名 arXiv 页无实质修订信号，按已有更早正式正文入口的同族公告处置，不由晚一版索引重新计分；仅在发现可定位的新论点或对照时重开差额。
- **Seed PhyWorld（ID126）**：[机构原研究条目](https://seed.bytedance.com/zh/public_papers/how-far-is-video-generation-from-world-model-a-physical-law-perspective)为题目、作者、完整摘要与 arXiv 链接；[官方 type1 参数](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)需请求头 `x-tt-locale: US`，19 个英文可见结果，`next_page_token=20`；目录原字段 `PublishDate=1730649600000` 是北京 11-04 00:00，非独立全文。[arXiv v1](https://arxiv.org/abs/2411.02385v1)唯一 v1 交稿 `2024-11-04T18:53:05Z`；按历史规则最早公告 `2024-11-05T01:00:00Z`，[DOI 原值](https://api.datacite.org/dois/10.48550/arXiv.2411.02385)为 `client=arxiv.content`、`state=findable`、`registered=2024-11-05T04:53:18.000Z`。整个包络落在北京 11-05，不证明全球首公开。 [作者 Pages commits](https://github.com/phyworld/phyworld.github.io/commits/main.atom)早于 arXiv；[公开 deployment 列表](https://api.github.com/repos/phyworld/phyworld.github.io/deployments?environment=github-pages&per_page=100)及 [首次尝试状态](https://api.github.com/repos/phyworld/phyworld.github.io/deployments/1926705823/statuses)给出 11-03 UTC 最初部署失败，后续记录如 [被替换部署](https://api.github.com/repos/phyworld/phyworld.github.io/deployments/1926713665/statuses)只余 `inactive`。其旧 Actions 网页 404，公开 API 403，不能把替换时钟当首次对外成功。[11-03 仓快照](https://github.com/phyworld/phyworld.github.io/blob/af1866edf6beba33dac3e855ebc892c077cc3108/index.html)和[11-04 仓快照](https://github.com/phyworld/phyworld.github.io/blob/bdaf62d66c1f495c8929a53a635da57461b6f3af/index.html)均已有核心实验与结论标题，变化以作者链接、预览和版式为主；现有 Git 物件不是当时公开。最近的 [11-05 05:08:23 UTC 实页](https://web.archive.org/web/20241105050823id_/https://phyworld.github.io/)返回 200、同题与正确 arXiv 链接，不能证明北京 11-04 已公开。仅获同版公开成功时钟或实际旧页时定点重开。
- **Meta 机构授权发布**：[官稿](https://about.fb.com/news/2024/11/open-source-ai-america-global-security/)的 `article:published_time` 与 JSON-LD 都是 `2024-11-04T17:00:21+00:00`（北京 11-05 01:00:21），日期标签单写美国本地 11-04。有使用条款语境，但不披露新的模型训练、实现或技术对照；不因此扫描任何相关应用或声称安全。
- **Haiku 3.5**：[11-04 API 日志](https://platform.claude.com/docs/en/release-notes/overview#november-4-2024)写明文本可用性，[原模型公告](https://www.anthropic.com/news/3-5-models-and-computer-use)为 10-22，11-04 日志未披露独立的新训练机制/评价结果；同一模型上线不重写原披露。 [AWS 同日公告](https://aws.amazon.com/about-aws/whats-new/2024/11/anthropics-claude-3-5-haiku-model-amazon-bedrock/)独立说明 AWS 服务可用性，不重复记模型。
- **Kimi**：[11-04 官方日志](https://platform.kimi.com/blog/posts/changelog#2024年11月4日)，[旧公测](https://platform.kimi.com/blog/posts/context-caching)中 Tier5 门槛、生命周期 API 与计费项，[08-07 通知](https://platform.kimi.com/blog/posts/cache-price-reduction)是另一较早的存储费用更改。不以历史价表覆盖当窗新费率。
- **百度千帆**：[API 月表](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年11月) 11-04 为模型精调支持说明中的超参配置更新；指向配置契约，没有明确新的算法和可比验证，无进一步技术增量证据。历史文心博客日期切片仍缺。

## 初筛与复核游标

- `2411.00734` 的 v1 Comments 有 ICCAD 2024/07/05 提交线索；定点核 ICCAD 2024 接收项目与 Crossref 未见该同核题名，v2 备注则变为 ISCA 2025 及 2024/11/23。两类标记不作为正式发布时钟，不从未命中推绝无更早公开；目前可采用的是当窗精确 v1 原榜与受限模拟证据。
- `2411.00743` 的 [作者页面](https://aashiqmuhamed.github.io/news/)10-15 为研讨会预告；[工作坊稿](https://openreview.net/pdf?id=pSmYVIwrt6)含检索与 TERM，未见 BiB/SHIFT；当前无法证明那个全文在 11-04 之前实已公开。只核 v1 新的探针和代理分账，不把同核心检索/TERM 另报首创。CLIP-RT 的公开推送可从 [GH Archive 原小时档](https://data.gharchive.org/2024-11-02-7.json.gz)事件 `43440908782` 重算；`public:true`、主支及 `head` 直接绑定下文固定 SHA。终审补核后新增 3 项及上述日期去重均通过。

已独立校准的第一批：Kimi 续期、MoNTA、CORAG、Miller Error Bars、PARTNR（先查早稿）、LLM-Inference-Bench（需确认配置可比才采用），代表性排除：Haiku 单纯 API 可用、Meta 窗外机构说明和 2411.00593 当版只以暂缓的应用任务作为关键实证。第二批准入校准：PT-PEFT（2411.00029）、VLM Binding（2411.00238）、RAR（2411.00776）、CDIM（2411.00359）、GSI（2411.00750）、Induction-Gram（2411.00066）；保留实证边界，检查具体早稿/版本信号。

已闭合的定点判断：

- **2405.18781、2408.06423：** 本批明确的修订各对应 v2、v3（提交字段分别为 `2024-11-01T01:45:27Z`、`2024-10-31T18:43:01Z`，只互证版本，不当日期）。前者核 v1/v2 的 Definition 5、Theorem 1～3、Remark 2、Appendix C Lemma 6；后者核 v2/v3 §4.4 与图 6 图注、两代独立图文件入口。只读受影响的文字和实验契约，不用图轴未核数值或旧图排名。
- **2411.00075（µP²）：** [精确 v1](https://arxiv.org/html/2411.00075v1) 在公告页；[作者机构 EPFL 的同名书目](https://www.epfl.ch/labs/lions/publications/)指出 2024-12-10～15 NeurIPS，精确题名检索也未获可核较早同正文；相关 HiLD 文档不是已证同族早稿。不用会议日替本批日期。Ch28 有原位 [§Optimizer 不是与参数化无关的旋钮](../../../../../books/part-04-training-system/28-pretraining.md#optimizer-不是与参数化无关的旋钮) 写入，非书稿作者回读当前落笔与原论文指定节，已有写后结果。
- **第三批独立校准及证据：** 2411.00062 EVA（不同的 OpenReview 家族，论坛挑战未提供可靠早发日；本日 arXiv v1 §3.3、§4.1/4.2 T1/T4/附 A），2411.00053 ACC-Debate（v1 §4–6，两个学习角色及同五轮但不等训练费用），2411.00304 Sugar（v1 §3.2、§4.6 T4(b)、附 B 的 VILA+LoRA/数据限）。均只做标准审阅，未追加无关附件。
- **代表性不入选：** 2411.00005 是已有代码数据合成方法的综述/分类，不提供改变生成选择的同条件新证据；2411.00042 用问题分类帮助单任务解题，摘要没有区分方案本身与新增数据/提示预算所致的设计边界；2411.00045 的专业能力量表仅在俄语教育测试，未显示新系统机制；2402.19047 注明会议版轻微编辑、2410.23126 更正 typo 并扩展相关工作，没有已知新机制/纠错结论。可见暂停关联材料与不安全的操作性内容没有进行扩展。

末轮 4 项定点处置：#119 `2411.00246`、#354 `2411.00734`、#358 `2411.00743` 确有与主题相关的具体改变，标准审阅正文见主报告。#257 `2411.00508` 的 [作者固定项目页](https://github.com/clip-rt/clip-rt.github.io/blob/4cefcf9fbd6941f4d38efa4f68dcbb45161bf1e0/src/pages/index.mdx) 已给 contrastive imitation、自然语言动作接口和相同 OpenVLA 任务对照，不是空项目壳；[原仓 commits](https://github.com/clip-rt/clip-rt.github.io/commits/main/?until=2024-11-02)同变更 `2024-11-02T07:16:28Z`，同一公开仓的 GH Archive PushEvent `2024-11-02T07:16:44Z`。不重复计为 11-04 同机制与对照首发，不用仓库证明全篇 PDF 更早。若有独立新证据只核新判断的具体差异。上述补核只待非作者回读，不扩为 721 个原始条目或全版队列。
