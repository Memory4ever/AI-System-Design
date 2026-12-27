# 2023-04-22：当日来源与第一批准入

窗口：2023-04-21 BJT，UTC [2023-04-20T16:00Z, 2023-04-21T16:00Z)；作者检查始于 2026-12-25T09:24+08:00。不是验收回执。

[精确 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20230421000000&to=20230421155959&filter=statuscode%3A200&output=json&fl=timestamp%2Coriginal%2Cdigest%2Clength)返回 91 条索引；[07:47:34Z 重放](https://web.archive.org/web/20230421074734id_/https://arxiv.org/list/cs/new) 200、Fri, 21 Apr 23 三栏 279 New / 40 Cross / 183 Replacements，1–502 结束。按登记的 12 个 CS 分类检索：模型/预训练/指令与优化、运行时/并行/GPU、搜索重排/Agent 规划与评价、融合/扩散/世界状态与动作（相关标题定点查漏）；原始整榜不是逐条阅读或候选计数。[同期日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)Thu 20:00 EDT 对应 04-21 08:00 BJT。

[DataCite 同日登记原查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content%20AND%20registered%3A%5B2023-04-20T16%3A00%3A00Z%20TO%202023-04-21T16%3A00%3A00Z%5D&page%5Bsize%5D=1000)共享实得 682 条；只用匹配的 `findable` 条目登记原时刻限定本文档中的 v1，不证明当天的官方公告全集或重要修订。五个拟入均已读当日公告所列完整题摘，初始日期以当日 New 及同日登记交叉检查。

| 拟入及登记时刻 UTC | 具体比较与边界 | 拟分与 owner |
| --- | --- | --- |
| [Adam instability](https://arxiv.org/abs/2304.09871v1) 00:50:34Z | 分开带 epsilon 的实际更新和用同一 moments 计算的诊断比；核 7B/30B/65B/546B 日志的阶段、时间相关性与双峰边界，不能由 clipping 或 loss 曲线独立辨认。 | 3+2+3=8；`TRAIN-PRETRAINING` |
| [Diffusion vs retrieval for augmentation](https://arxiv.org/abs/2304.10253v1) 00:59:41Z | 增强方法的表观收益可能来自预训练外部数据，而非生成；用扩散训练来源库做近邻检索对照，比较生成和可复取真实样本，限制在下游视觉任务。 | 3+2+2=7；`TRAIN-DATA` |
| [Collaborative Diffusion](https://arxiv.org/abs/2304.10530v1) 01:06:22Z | 联训多条件模型之外，已训单条件去噪器可在每步/位置由学习的权重汇合；需分清基模型不重训与新增 meta-network 训练，核双条件对照而非上线声明。 | 2+2+2=6；`MULTIMODAL-GENERATIVE-PARADIGMS` |
| [AdaTest++](https://arxiv.org/abs/2304.09991v1) 00:53:25Z | 自动生成测试之外，维护人工假设和证据组织的中间状态；核相对 AdaTest 的实际交互变化、用例发现在相同研究条件下是否可归因，不把质性研究称量化安全保证。 | 2+2+2=6；`PLATFORM-EVALUATION-SYSTEM` |
| [Why Does ChatGPT Fall Short in Answering Questions Faithfully?](https://arxiv.org/abs/2304.10513v1) 01:05:59Z | 将 open-domain QA 失败拆成知识记忆、关联和推理，并分别提供外部知识、关联提示与推理引导来检验，不把总体 benchmark 分数作为定位；需核实际干预是否分离混杂。 | 2+2+2=6；`PLATFORM-EVALUATION-SYSTEM` |

代表排除（题摘或官方原文实际检查）：[VPT](https://arxiv.org/abs/2304.10505v1)用冻结多类公开编码器/语言骨干作视频任务，但公开题摘明确只有早期学习结果，未见比较可以支持其胜过联合预训练设计；[Phoenix](https://arxiv.org/abs/2304.10453v1)发布多语模型与资源，完整题摘仅相对性能/语言范围，尚无独立机制或受控资源/质量边界；[Anything-3D](https://arxiv.org/abs/2304.10261v1)以 BLIP/SAM/扩散组合服务单视角对象重建，需要保注意观测不足；当前摘要没有隔离这组组合相对于现有单视图先验流程的通用机制；[TiDE](https://research.google/blog/recent-advances-in-deep-long-horizon-forecasting/)是传统时间序列领域本窗博客，原站 [Atom](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-20T16%3A00%3A00Z&published-max=2023-04-21T16%3A00%3A00Z&max-results=50)只有这一条，原 `2023-04-20T13:26:00.002-07:00`→BJT 04-21 04:26，读方法与范围后不作语言模型系统机制。

## 修订核对与续跑

已取得并对比二版 PDF 的可抽取文字，核相关正文；未以文字 diff 证明图像、模型工件逐字节相同。

- [Hyena v2 第 20 页](https://arxiv.org/pdf/2302.10866v2#page=20) → [v3 第 20 页](https://arxiv.org/pdf/2302.10866v3#page=20)，当窗 Replacements，v3 原提交 04-19 20:08:39Z。v2 在原句 “train a 153M model to completion” 将训练称为完成；v3 删除 “to completion” 但仍报 153M、130B 与 PPL 9.8，且两版第 35 页的 MultiRC 对照沿用 153M/130B。v3 新增相近 GPT 参数量下略低 LR 的建议，同段说明仍用 GPT 标准超参数；没增加对该建议的独立受控试验。本日受限纠正经独立校准，不重复评分，不改 Ch22 默认配方。
- [EVAPORATE v1 第 13 页](https://arxiv.org/pdf/2304.09433v1#page=13) → [v2 第 13–14 页](https://arxiv.org/pdf/2304.09433v2#page=13)，当窗 Replacements，v2 提交 04-20 04:12:38Z。30 页，§4.4.1 把被误写为随文件数上升较有效率的 `DIRECT` 更正为 `CODE+`；与 Figure 3、Table 3 和 BJT 04-20 v1 已核机制一致。表 3 的数值不变，其他把产品族泛称收窄到 `CODE+` 的措辞不创造新性能。作为重要纠正经独立校准，不重评分，Ch79 维持原段。
- [DiffFit v1](https://arxiv.org/pdf/2304.06648v1) → [v2](https://arxiv.org/pdf/2304.06648v2)，本窗 Replacements；v2 原提交 04-20 12:44:17Z。27 页文字的影响边界为介绍、相关工作措辞与数据集描述，§3 方法/主要表无新增；此次不因版本号重收。
- [Low-code LLM v1](https://arxiv.org/html/2304.08103v1) → [v2](https://arxiv.org/html/2304.08103v2)，本窗 Replacements；归一版本印记后的差额是摘要指针改为仓库 `TaskMatrix`，两版正文仍是相同显式可编辑计划、已确认后执行与四演示；未由改链接推断新版本实质或当天制品发布。
- [Unite and Conquer v1](https://arxiv.org/html/2212.00793v1) → [v2](https://arxiv.org/html/2212.00793v2)，本窗 Replacements；归一 HTML 版本印记、原投稿日期和图像路径中的版本号后，无可见正文变更；未据此声称全部图像比特相同。没有可核的新组合机制或影响已核结论的纠错，代表排除。

**第二批首公开已准入：**[A Latent Space Theory for Emergent Abilities in Large Language Models](https://arxiv.org/abs/2304.09960v1)。同窗实际 New；[单 DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2304.09960) `arxiv.content`/`findable`、v1 原提交 `2023-04-19T20:45:01Z`、`registered=2023-04-21T00:52:41Z`，与同期公告下界 `2023-04-21T00:00Z` 给出同一 BJT 04-21 日而非精确公布时刻。读完整确版题摘及 [§§2–3、5、8](https://arxiv.org/html/2304.09960v1#S5)，原任务已可辨识和同任务仍有歧义的边际条件分开。理想生成边际、同一潜在意图独立抽取和 Fig. 2 右的小型合成语言模拟支撑限定性的解释，不认证真实 LLM 内部程序或通用更多示例效应。`2+1+2=5` 标准完成、仅报告；现行 [WORLDVIEW-LLM-INTELLIGENCE 的先验与任务支持](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#任务分布与先验决定程序适用在哪里)已按任务条件、独立性、分布支持分别解释；不改书，不搬用后续 v2 式 (8)。

**验收：**六项初发和两项纠正均进入日报；[PRE](BOOKS_PRE_INDEPENDENT.md)、[实际 Ch27 POST](BOOKS_POST_CH27_INDEPENDENT.md)、[实际 Ch28 POST](BOOKS_POST_CH28_INDEPENDENT.md)及[整日非作者回执](FINAL_INDEPENDENT.md)均通过。Ch27 `SF-2023-ARXIV-2304-10253` 在合成数据导言第三段后、StableRep 前；Ch28 `SF-2023-ARXIV-2304-09871` 在逐层更新诊断的原 `eps` 段后、动态控制小标题前。两章均已释放，未改其他 Books；外部保留按日报 §5 定点重开，未恢复的目录不作为零发布结论。

## 当窗机构补检原件与停止点

精确 CDX `matchType=exact`、状态 200 筛选、`from=20230420160000` 到 `to=20230421155959`、`limit=5`（各结果未达到上限），按 OpenAI Research、Anthropic Research、DeepMind Publications、Google Research pubs、FAIR Publications、Qwen、DeepSeek、Kimi Platform Blog、MiniMax、Z.ai Research、ERNIE 技术博客的官方/历史路径查询。10 个可用查询中仅 OpenAI 与 Anthropic 有索引，DeepMind、Google、FAIR、Qwen、Kimi、MiniMax、Z.ai、ERNIE 八个入口返回 200/空；DeepSeek 000，8 秒加一次重试均超时。空结果只证指定归档键；非逐机构文章穷举。具体示例 [FAIR CDX](https://web.archive.org/cdx/search/cdx?url=ai.facebook.com%2Fresearch%2Fpublications%2F&matchType=exact&from=20230420160000&to=20230421155959&filter=statuscode%3A200&fl=timestamp%2Coriginal&limit=5&output=json)。

- [OpenAI 23:59:46Z 重放](https://web.archive.org/web/20230420235946id_/https://openai.com/research)实际 200。首面 20 个正文链接（不把 Overview 链接计入）；最新两条 GPTs are GPTs 03-17、GPT-4 03-14，读到 2022-01 的旧条目停止，未遍历旧年份。与定日 RSS 1492 条原发布字段转换结果（本窗空）互补，不声称另一历史出版通道覆盖。原 HTML `/tmp/asd-20230421-openai-raw.html`。
- [Anthropic 22:08:13Z 重放](https://web.archive.org/web/20230420220813id_/https://www.anthropic.com/research)实际 200。正文链接 16 个含 2022-04 置顶精选；顺序列表从 2023-03-16 Privileged Bases、02-15、01-05 到 2021-12-01。快照最新日期低于当窗，不代当日后段或 News；原 HTML `/tmp/asd-20230421-anthropic-raw.html`。
- Google [Atom 1/1](https://www.blogger.com/feeds/8474926331452026626/posts/default?published-min=2023-04-20T16%3A00%3A00Z&published-max=2023-04-21T16%3A00%3A00Z&max-results=50)及 TiDE 范围处置见上；这是博文窗，Google/DeepMind 论文日入口另作缺口。小米 [2025 中报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)实际确认 MiMo 推出月，不作泛集团历史断言。ChatGLM-6B 与 ERNIE develop 日期 REST 均有成功 `200=[]`，不是机构研究或全分支历史覆盖。
