# 2024-03-01 Daily：来源发现与筛选

[回日报](../../01/README.md)。默认来源窗是北京时间 2024-02-29，UTC 半开区间 `[2024-02-28T16:00:00Z, 2024-02-29T16:00:00Z)`。首批日期复核记于 2026-12-03T06:41:41+08:00。本日不使用 Catchup，不扫描每周来源；混元及不可分同族、暂停的 OpenReview 具名身份与 AI for Science 不打开原文、不评分、不进入 Books。

## arXiv 原件与停止位置

- 原件：[2024-02-29 04:03:08Z 的 arXiv CS 公告](https://web.archive.org/web/20240229040308id_/https://arxiv.org/list/cs/new)，原响应 1,305,390 bytes，SHA-256 `9b2e1226d322cde68c4fae5f1343d8092e3efcbe1004c3539ee6e453b610b4c4`。单页声明 1–667，实际 667 个唯一 base ID；New #1–356、Cross #357–405、Replacement #406–667 全部标 `Thu, 29 Feb 24`。捕获时钟不是论文的实际公告时刻。[CDX 窗口重放查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew%2A&from=20240228160000&to=20240229155959&output=json&filter=statuscode:200&fl=timestamp,original,digest)原件 digest `5T5HAMQUK3DKQJXC6MK5LOVMPMXQQJQ7`，当日后续 04:04、04:06、04:34Z 等同摘要。
- [较早 01:04:27Z 回放](https://web.archive.org/web/20240229010427id_/https://arxiv.org/list/cs/new)仍是 `Wed, 28 Feb 24`（754 条），首项 [2402.16853](https://api.datacite.org/dois/10.48550/arXiv.2402.16853)为 `findable`，登记 `2024-02-28T03:48:22.000Z`，不能只按抓取时间纳入。直接公告与[当期官方排程（2024-01-02）](https://github.com/arXiv/arxiv-docs/blob/13add154e884df8501b38a929340c452660dac29/source/help/availability.md)一致：常规 Wednesday 20:00 EST 对应 Thursday 01:00Z、09:00 BJT，02-29 无节假日例外；这不是对每条的精确公开时刻断言。
- [DataCite 本窗登记](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-02-28T16%3A00%3A00.000Z+TO+2024-02-29T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=name)：`meta.total=804`、实际 804 个 findable IDs，范围 `04:05:23Z`～`04:25:11Z`；New 356 与 Cross 49 全部匹配；Replacement 没有在本窗新登记的 ID。例：[2402.17785](https://api.datacite.org/dois/10.48550/arXiv.2402.17785)登记 `2024-02-29T04:05:43.000Z`，与同一 BJT 日期的原公告相符。仅作身份和公告交叉验证，不把注册时间赋给论文，也不把 804 个 DOI 算作项目候选。
- 主题入口按 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的主、交叉分类去重，原榜中的分类入口规模为 New/Cross/Replacement `283/36/203`。实际筛面用语言模型/Tokenizer/长上下文与序列建模，微调、PEFT、梯度、稀疏与分布式，低比特、解码与推理执行，模态表示/条件生成/闭环控制，评估、检索与 Agent 机制／反证。用同义标题及分类对应的标题作补检，按完整题摘判断可能相关项；不把这些计数当逐项全文审阅。Replacement 只为具名可能改变机制、评价、纠错或结论的版本恢复旧、新稿，不把会刊标记或普通修字当成对设计的增量。

## 首批准入校准

报告作者向独立复核者提交 New #10 [DropBP-v1](https://arxiv.org/abs/2402.17812v1)、#11 [Prediction-Powered Ranking-v1](https://arxiv.org/abs/2402.17826v1)、#276 [Tokenization-v1](https://arxiv.org/abs/2402.18376v1)、#335 [RNN/Transformer Retrieval-v1](https://arxiv.org/abs/2402.18510v1)，并抽样检查音乐应用型组合（#1）和领域图回归（#3）。校准约束：区分形状/资源/学习能力、解释证据适用范围、只为主题命中不充分的项目保留具体排除原因。2026-12-03 独立复核者 `/root` 确认首批准入；这不是其他材料或整日报的验收。

| 原榜样本 | 初筛判断 |
| --- | --- |
| #1 [ByteComposer-v1](https://arxiv.org/abs/2402.17785v1) | 题摘说明用既有符号音乐生成与 LLM 编排构思、草稿、改修和选择，文章增量是具名音乐应用及作曲家评价；未建立可复用的新增执行状态、控制或学习机制。不评分。 |
| #3 [Label Informed Contrastive Pretraining for Node Importance Estimation-v1](https://arxiv.org/abs/2402.17791v1) | 题摘给出标签引导的节点重要度估计；不把单项知识图训练任务的得分直接当成语言模型学习或检索机制的增量。不评分。 |
| #15、#138 | 仅记录原榜身份位置；攻防双用内容与操作性方法不进入报告或 Books，不展开、不转述，不评分。 |
| #8、#18、#95、#235、#346、#353 | 由领域题名及必要题摘判为 AI for Science、医学等当前暂缓范围，不从通用 owner 绕回。不评分。 |

## 校准扩查：代表性排除与修订审阅边界

| 原榜样本 | 再读后处置 |
| --- | --- |
| #36 [Researchy Questions](https://arxiv.org/html/2402.17896v1) | §5 用同一 GPT-4 作生成与 judge，查询日志有多视角，但点击和用户停留时间不能测子问或证据充分性；Table 5 只报告具名数据上的分解比较，不新增已验证的独立判分方法。不评分。 |
| #51 [CLIPS](https://arxiv.org/html/2402.17930v1) | §2 把 LLM likelihood 接入已知目标集合和可模拟的逆规划；Table 1 的两个闭域支持该任务里的融合，未显示通用执行、状态与权限接口的新机制。仅作该原榜的场景线索，不评分。 |
| #99 [ResLoRA](https://arxiv.org/html/2402.18039v1) | §§3–4 和 Table 3 的训练 shortcut 及统计合并依赖所选结构，未控制额外跨块开销和等成本收敛；局部 NLG/NLU 或生成变化不足以推出可迁移的 adapter 或部署合同。 |
| #130 [Polos](https://arxiv.org/html/2402.18091v1) | Tables 1–4 验证图像描述指标，仍依赖专用参考、标签与任务人口；监督回归形态的变化没有建立跨任务的人评构念替换或稳定性条件。 |
| #260 [Bonito](https://arxiv.org/html/2402.18334v1) | §§4–7 按已知任务属性生成 QA/NLI 数据，无需目标人标是该数据实验价值；不同生成器消融并未说明通用学习／数据治理接口发生改变。 |
| #279 [EvoLLM](https://arxiv.org/html/2402.18381v1) | §§4–7 将目标值反馈写为数字 prompt，主要验证小维度函数和具名任务，未改变一般搜索控制、模型训练或实际计算预算约束。 |
| #334 [Orchid](https://arxiv.org/html/2402.18508v1) | §§3–4 将整段数据条件卷积用于合成回忆、BERT/GLUE 与 ViT；这个原稿没有按匹配预算验证 causal 序列增量执行或强长文检索边界，先不把本地替换和精度曲线作为设计证据。 |
| #351 [时间受限 Forecasting](https://arxiv.org/html/2402.18563v1) | §6 全题表现与选择性回答使用不同总体，限制历史文本发布时间防泄漏是评估前提；新闻预测台架没有形成新的通用检索／集成机制或可复用验收协议。 |
| #13 [Stable LM 2 1.6B](https://arxiv.org/abs/2402.17834v1) | 模型权重 [Stable LM 2 1.6B](https://huggingface.co/stabilityai/stablelm-2-1_6b) 标注 2024-01-18 已发布；技术报告的训练、端侧和消融说明作为可查工件背景，不把单一型号／平台的配置测量写成新的通用机制。 |
| #553；#619；#626；#635；#637 | TFMQ v1→v2、Spatial Memory v1→v2、ListT5 v1→v2、Memory GAPS v1→v2、NL2GQL v1→v2 的对应 HTML 对读，机制与关键对照未变化（Spatial Memory 是致谢变化，Memory GAPS 是引用 URL 调整）。不重复计数。 |
| #605 [Symbolic Multi-Step Reasoning](https://arxiv.org/html/2402.11917v2) | v1→v2 图/表说明微调，其中 §5 的长路径说明重新表述寄存阶段，所称向后链式计算、长度限制及干预结论未变，不作影响设计的修订。 |
| #621 | 同一跨领域扩散优化家族的版本差分未用于报告；含已暂缓的领域研究，未采用其生物任务、技术或评价内容。 |

原榜 Replacement 中通过门槛的 5 项，正文分别链接精确版本、旧版本与变更边界；未把 arXiv 的 UTC submitted 字段误当公告。New #335 RNN v2 与 New #355 DPA v2 虽在 02-29 UTC 提交，按纽约截止时间最早下一北京时间日才可公开，不把现代默认版本混入当次 v1。对 24 项新稿和 5 个修订的当前官方页轻检可读的撤回、纠错、修订和期刊提示；本日只采用精确历史版本，已知 RNN 后续实质修订另有定点回链。

## 固定来源：有界历史检查与外部保留

- OpenAI：当窗 [Research 回放](https://web.archive.org/web/20240229042639id_/https://openai.com/research)为 345,172 bytes 的精选 Research index；[RSS](https://openai.com/news/rss.xml) 实读 1437 项，从日期字段扫描到 2015-12-11。两者都未定位当窗的目标技术研究发布。
- Anthropic：[窗内 RSC 回放](https://web.archive.org/web/20240229010538id_/https://www.anthropic.com/research?_rsc=1nao1)与 12:21Z 版本同 digest `SASXMWOYIUL6MPABIUVR3SSHOP5EQQVZ`，实际可用响应 124 bytes，不构成目录；新闻确认 Claude 3 属 03-04。可接受同期 Research/News HTML 或当时项目原作者日期。
- DeepMind：[p5](https://deepmind.google/research/publications/page/5/) 两张 02-29 卡中，[Bad Students](https://deepmind.google/research/publications/62998/)对应 [2312.05328 的贡献家族](https://arxiv.org/abs/2312.05328)，该家族 v3 提交 02-14，下一 v4 在 10 月且本窗原公告无新增；[VITO](https://deepmind.google/research/publications/15533/)对应 [NeurIPS 2023 论文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/cf57022dff0929796f85ac99d7cefa86-Abstract-Conference.html)，两个卡片都不是研究贡献首次公开，未见变更理由。相邻 02-27、03-01 切开；Google Research 另有年筛和 2 月博客，年筛不能替未取得机构日级出版清单。
- Meta：2024-02-28T16:09:19Z [CV 回放](https://web.archive.org/web/20240228160919id_/https://ai.meta.com/research/computer-vision/)可读（112,524 bytes），给 Latest Publications/News 精选，不是所有机构条目；另一个当窗抓取为旧 [TextStyleBrush](https://ai.meta.com/research/publications/textstylebrush-transfer-of-text-aesthetics-from-a-single-example/)身份，不当新技术。在途材料需 FAIR 同期可读日期或相关项目首发。
- Qwen、DeepSeek、Z.ai、ERNIE 的具名历史在 REST 403 后已用官网 HTML 备用。查询 `since=2024-02-28&until=2024-03-02`，以嵌入 `commitsRoute.filters.pagination` 的前后页均为 false 封口，再按 `committedDate` 换算 BJT。Qwen（Qwen1.5 URL 重定向同仓后继名称 Qwen3）有 5 条邻近、0 条窗内；DeepSeek-Coder 1 条邻近、0 条窗内；PaddlePaddle/ERNIE 批次为空。ChatGLM3 有 7 条邻近、4 条窗内，3 个 merge 包装与 [a103d807](https://github.com/zai-org/ChatGLM3/commit/a103d807e4502dae673ba9e1b9718fd30d4fd3cb) 对应 [PR #896](https://github.com/zai-org/ChatGLM3/pull/896)：差分只改 `openai_api_demo/langchain_openai_api.py` 的调用从 `run()` 到 `invoke()`、输入键和返回 text 获取，无模型及服务协议变更。不把 commit 时间当成可证明的首次公开时间，也不推及其他分支。
- Moonshot：[当窗官网回放](https://web.archive.org/web/20240229125732id_/https://www.moonshot.cn/)仅 2,381 bytes 的动态壳，现代 Kimi Blog 13,388 bytes 开发者入口与组织页面未提供当期日志，补查仍需同期平台公告或原作者带日期技术发布。
- Seed：一方请求加 `x-tt-locale: US`，`publish_year=2024`；论文页 token 0/20/40/60 返回 19/18/10/0 对 total=52，已读取最末卡是年初 Depth Anything。夹住窗口的是 MegaScale `1708617600000`（02-23 BJT）和 SDXL-Lightning `1709308800000`（03-02 BJT），这些目录日期不移动各自原 arXiv 的首公告。Blog 2024 首结果只 2 条，提供的 cursor/年筛不解释为完整；可补当期日期有效的历史目录或 Seed 作者原材料，不作零命中。
- ERNIE 的 [erniebot 发布数据](https://pypi.org/pypi/erniebot/json)给 v0.5.2 02-26T08:13:53Z、0.5.3 02-28T06:32:51Z；与具名主支均无当窗技术事件，但现博客未回到本日，若后来有正式文心技术稿只定点恢复。
- MiMo 从第一方权重、项目和技术报告恢复公开时段为 2025 年以后，此窗不是该源有效时段。MiniMax 检查英／中 Blog、Agent 技术页、同名组织和官方域限日入口，当前材料未能抵达本窗，需要当期 MiniMax 研究日志或技术稿日期，不能证零。

## 具名触发和停止点

- USENIX FAST ’24 官方目录对训练存储和 LLM/Vision 工作量切片检查后停于同届公开技术日程，不扩扫往届。公开论文可下载起始 02-27；跨窗安排的讨论 panel 不等机制原稿。
- MiniLLM 的 [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8ac015d409635f196f9e3e9dcfb9a94e-Abstract-Conference.html)及未暂停的 [OpenReview 5h0qf7IBZZ PDF](https://openreview.net/pdf?id=5h0qf7IBZZ)只支持同族与发表身份；论坛给 verification challenge，公开 API 没恢复修订公开时间。02-29 arXiv 修订日期仍由原榜确定，不把会议出版移入窗口，也不对其 OpenReview 修订序列作首公开判断。只在取得该具名家族的原修订公开字段和对应全文后重开该侧。
- 冻结交接：29 个家族中 24 个新稿、5 个 Replacement，17 深入、12 标准；两处 Books 正文由独立复核者校验了实写前后，整日仍待主会话作完整原件抽查与 §6 验收。
