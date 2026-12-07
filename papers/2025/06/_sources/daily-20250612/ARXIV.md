# 2025-06-12 历史 Daily：arXiv 恢复

窗口为 2025-06-11 北京时间自然日；执行于 2026-11-23 上午（+08:00）。未使用旧 Weekly 反推。
[cs.CL catchup 真实参数](https://arxiv.org/catchup?subject=cs.CL&date=2025-06-10&include_abs=True) 返回 “Catchup only allowed for past 90 days”，不能当作当日无材料。
改查官方分类月页与 arXiv 注册方的 DOI 元数据，不按搜索时间或 arXiv 提交时间归属。

## 有界发现与停止点

1. [DataCite DOI 列表](https://api.datacite.org/dois?client-id=arxiv.content&page%5Bsize%5D=100&query=registered%3A%5B2025-06-10T16%3A00%3A00Z%20TO%202025-06-11T15%3A59%3A59.999Z%5D)：同一查询按 `page[number]=1…11` 分页（1000+36 条）；去重仍 1036 个 DOI。连续 ID `2506.08016–2506.09051`；登记最小/最大为 `2025-06-11T01:33:43Z` / `2025-06-11T01:58:51Z`。只是宽登记导航、不是逐项审阅队列；延迟登记可能漏在区间外。
2. 12 个官方分类的 2025-06 月页按 `show=1000` 至最后一页，只提取上述 ID 界内标题；主分类和跨类分段可能在不同页面。合并 475 个唯一标题，再限定模型架构/对齐、长上下文/推理、Agent/检索、多模态生成/交互、训练、GPU 算子与平台观测；明确是应用或传统学科旁支的不转为待审队列。补看系统分类标题和候选作者页。约定停查来源未请求。
3. 获取了 101 条可能相关的精确 v1 题摘及其官方版本记录；下表另含 2 条从作者入口定点取得的 arXiv 原件。初期保留的题名与题摘线索不是待审队列；最终真正有具体增量的家族及其证据在日报，日期无法限定的具名项在本页「补查与复核停点」。不把宽目录和仅导航线索算作审阅。

| 分类 | 月页条数 | 实查 skip:页内条数 | 导航 ID 区间中（未跨类去重） |
| --- | ---: | --- | ---: |
| [cs.CL](https://arxiv.org/list/cs.CL/2025-06?skip=0&show=1000) | 2433 | 0:1000; 1000:1000; 2000:433 | 109 |
| [cs.LG](https://arxiv.org/list/cs.LG/2025-06?skip=0&show=1000) | 4225 | 0:1000; 1000:1000; 2000:1000; 3000:1000; 4000:225 | 206 |
| [cs.DC](https://arxiv.org/list/cs.DC/2025-06?skip=0&show=1000) | 312 | 0:312 | 13 |
| [cs.AI](https://arxiv.org/list/cs.AI/2025-06?skip=0&show=1000) | 4139 | 0:1000; 1000:1000; 2000:1000; 3000:1000; 4000:139 | 184 |
| [cs.CV](https://arxiv.org/list/cs.CV/2025-06?skip=0&show=1000) | 3131 | 0:1000; 1000:1000; 2000:1000; 3000:131 | 130 |
| [cs.RO](https://arxiv.org/list/cs.RO/2025-06?skip=0&show=1000) | 894 | 0:894 | 41 |
| [cs.AR](https://arxiv.org/list/cs.AR/2025-06?skip=0&show=1000) | 149 | 0:149 | 6 |
| [cs.PL](https://arxiv.org/list/cs.PL/2025-06?skip=0&show=1000) | 61 | 0:61 | 3 |
| [cs.OS](https://arxiv.org/list/cs.OS/2025-06?skip=0&show=1000) | 21 | 0:21 | 1 |
| [cs.PF](https://arxiv.org/list/cs.PF/2025-06?skip=0&show=1000) | 65 | 0:65 | 2 |
| [cs.IR](https://arxiv.org/list/cs.IR/2025-06?skip=0&show=1000) | 355 | 0:355 | 14 |
| [cs.MA](https://arxiv.org/list/cs.MA/2025-06?skip=0&show=1000) | 183 | 0:183 | 5 |

## 日期原字段和筛选状态

[当时的 arXiv 公告/发号规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)；
[DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。
对于表中提交晚于 `2025-06-09T18:00Z` 且不晚于 `2025-06-10T18:00Z` 的活动 v1（ET 14:00），
日程最早界是星期二 ET 20:00 = `2025-06-11T00:00Z`（北京 08:00）。
DataCite JSON:API 的同号 DOI 为 `state=findable`、`relationships.client.data.id=arxiv.content`，取 `attributes.registered` 为可能上界；
精确 DOI 查询形式：`https://api.datacite.org/dois/10.48550/arXiv.<ID>`。两界都在北京 06-11 才能限定 arXiv 公告日，
不代表实际公告时刻或证明没有更早作者公开。遇到早稿、修订信号或身份差异再点开对应原件。
`08018/08022/08027/08060/08074` 最早界早于北京 06-11，不能截断；`09113` 上界跨到 06-12。
`09985` 按 Meta 直接发布归属；它的 arXiv 公告界均在北京 06-12。

| 精确原始版本 | 分类导航 | arXiv v1 提交原字段 | DataCite registered 原字段 | 初筛或处置 |
| --- | --- | --- | --- | --- |
| [2506.08018v1](https://arxiv.org/abs/2506.08018v1) | cs.LG, cs.AI | Sun, 18 May 2025 07:04:53 UTC | 2025-06-11T01:33:46Z | 日期跨窗：梯度分配 KV 精度 |
| [2506.08022v1](https://arxiv.org/abs/2506.08022v1) | cs.CL, cs.LG, cs.AI, cs.CV | Tue, 20 May 2025 03:59:05 UTC | 2025-06-11T01:33:52Z | v1 日期跨窗：视文模态偏好；v2 虽当窗提交，正常公告最早为北京 06-12 |
| [2506.08027v1](https://arxiv.org/abs/2506.08027v1) | cs.LG, cs.DC, cs.AI | Fri, 30 May 2025 21:08:15 UTC | 2025-06-11T01:33:59Z | 日期跨窗：MXFP8 舍入与发散 |
| [2506.08060v1](https://arxiv.org/abs/2506.08060v1) | cs.LG, cs.AI | Mon, 9 Jun 2025 08:37:19 UTC | 2025-06-11T01:34:45Z | 日期跨窗：SFT 与 inference-time 等价的理想边界 |
| [2506.08074v1](https://arxiv.org/abs/2506.08074v1) | cs.CL, cs.AI, cs.IR | Mon, 9 Jun 2025 17:58:35 UTC | 2025-06-11T01:35:05Z | 日期跨窗：命题/主题多跳检索 |
| [2506.08119v1](https://arxiv.org/abs/2506.08119v1) | cs.AI | Mon, 9 Jun 2025 18:20:12 UTC | 2025-06-11T01:36:12Z | PRE 及标准审阅：分别测可执行与任务完成；工具数反差未控制任务 |
| [2506.08120v1](https://arxiv.org/abs/2506.08120v1) | cs.CL | Mon, 9 Jun 2025 18:20:18 UTC | 2025-06-11T01:36:13Z | 题摘导航（未进入独立审阅队列） |
| [2506.08123v1](https://arxiv.org/abs/2506.08123v1) | cs.CL | Mon, 9 Jun 2025 18:24:57 UTC | 2025-06-11T01:36:18Z | PRE 及深入审阅：可编辑 QA 反馈、同训练步数对照；非绝对安全 |
| [2506.08125v1](https://arxiv.org/abs/2506.08125v1) | cs.CL, cs.LG | Mon, 9 Jun 2025 18:27:26 UTC | 2025-06-11T01:36:21Z | PRE 通过、标准审阅：正确性条件探索/压缩，保留 AIME 原始准确率反侧 |
| [2506.08136v1](https://arxiv.org/abs/2506.08136v1) | cs.CL | Mon, 9 Jun 2025 18:39:48 UTC | 2025-06-11T01:36:37Z | 题摘导航（未进入独立审阅队列） |
| [2506.08149v1](https://arxiv.org/abs/2506.08149v1) | cs.AI, cs.RO | Mon, 9 Jun 2025 18:56:40 UTC | 2025-06-11T01:36:54Z | 题摘导航（未进入独立审阅队列） |
| [2506.08164v1](https://arxiv.org/abs/2506.08164v1) | cs.LG | Mon, 9 Jun 2025 19:23:05 UTC | 2025-06-11T01:37:16Z | PRE 及标准审阅：双层目标和局部方向约束，保留实际遗忘/保留反侧 |
| [2506.08171v1](https://arxiv.org/abs/2506.08171v1) | cs.AI | Mon, 9 Jun 2025 19:33:30 UTC | 2025-06-11T01:37:26Z | 题摘导航（未进入独立审阅队列） |
| [2506.08184v1](https://arxiv.org/abs/2506.08184v1) | cs.CL, cs.AI | Mon, 9 Jun 2025 19:49:11 UTC | 2025-06-11T01:37:44Z | PRE 通过、标准审阅：等长与覆盖值对照 |
| [2506.08194v1](https://arxiv.org/abs/2506.08194v1) | cs.CV | Mon, 9 Jun 2025 20:11:21 UTC | 2025-06-11T01:37:58Z | 题摘导航（未进入独立审阅队列） |
| [2506.08210v1](https://arxiv.org/abs/2506.08210v1) | cs.CL, cs.LG, cs.AI, cs.CV | Mon, 9 Jun 2025 20:29:53 UTC | 2025-06-11T01:38:26Z | 日期终态保留：arXiv 公告落窗，CVPR 同族全文公开日未定 |
| [2506.08226v1](https://arxiv.org/abs/2506.08226v1) | cs.LG | Mon, 9 Jun 2025 20:52:04 UTC | 2025-06-11T01:38:48Z | 排除：Allen–Cahn/Navier–Stokes PDE operator learning；本窗无当前主线迁移证据 |
| [2506.08227v1](https://arxiv.org/abs/2506.08227v1) | cs.CV | Mon, 9 Jun 2025 20:53:43 UTC | 2025-06-11T01:38:49Z | PRE 通过、标准审阅：caption-only 盲对照 |
| [2506.08243v1](https://arxiv.org/abs/2506.08243v1) | cs.LG, cs.AI | Mon, 9 Jun 2025 21:21:12 UTC | 2025-06-11T01:39:12Z | 题摘导航（未进入独立审阅队列） |
| [2506.08249v1](https://arxiv.org/abs/2506.08249v1) | cs.CL | Mon, 9 Jun 2025 21:32:47 UTC | 2025-06-11T01:39:20Z | 题摘导航（未进入独立审阅队列） |
| [2506.08266v1](https://arxiv.org/abs/2506.08266v1) | cs.CL, cs.LG, cs.AI | Mon, 9 Jun 2025 22:03:56 UTC | 2025-06-11T01:39:45Z | PRE 通过、深入审阅：独立候选验收数据、NSF 及固定代价约束 |
| [2506.08292v1](https://arxiv.org/abs/2506.08292v1) | cs.CL, cs.LG | Mon, 9 Jun 2025 23:49:14 UTC | 2025-06-11T01:40:22Z | 题摘导航（未进入独立审阅队列） |
| [2506.08295v1](https://arxiv.org/abs/2506.08295v1) | cs.CL, cs.LG, cs.AI | Mon, 9 Jun 2025 23:56:41 UTC | 2025-06-11T01:40:26Z | 题摘导航（未进入独立审阅队列） |
| [2506.08297v1](https://arxiv.org/abs/2506.08297v1) | cs.AI, cs.CV | Tue, 10 Jun 2025 00:03:19 UTC | 2025-06-11T01:40:29Z | 题摘导航（未进入独立审阅队列） |
| [2506.08311v1](https://arxiv.org/abs/2506.08311v1) | cs.AI | Tue, 10 Jun 2025 00:41:54 UTC | 2025-06-11T01:40:49Z | 题摘导航（未进入独立审阅队列） |
| [2506.08316v1](https://arxiv.org/abs/2506.08316v1) | cs.LG | Tue, 10 Jun 2025 00:58:25 UTC | 2025-06-11T01:40:56Z | PRE 及深入审阅：已知时钟与上一状态；Ch24 实改独立写后待验 |
| [2506.08337v1](https://arxiv.org/abs/2506.08337v1) | cs.LG | Tue, 10 Jun 2025 01:46:42 UTC | 2025-06-11T01:41:26Z | 排除：v1 §5 Thm.5.1 独立噪声条件不支持全程强误差界 |
| [2506.08343v1](https://arxiv.org/abs/2506.08343v1) | cs.CL | Tue, 10 Jun 2025 01:54:04 UTC | 2025-06-11T01:41:35Z | 题摘导航（未进入独立审阅队列） |
| [2506.08351v1](https://arxiv.org/abs/2506.08351v1) | cs.CL, cs.AI, cs.CV | Tue, 10 Jun 2025 02:09:48 UTC | 2025-06-11T01:41:46Z | PRE 通过、标准审阅：与全程 CFG 的图像/视频评估和成本边界 |
| [2506.08352v1](https://arxiv.org/abs/2506.08352v1) | cs.IR | Tue, 10 Jun 2025 02:09:57 UTC | 2025-06-11T01:41:47Z | PRE 通过、标准审阅：依赖满足后调度，不采未配平的时延归因 |
| [2506.08359v1](https://arxiv.org/abs/2506.08359v1) | cs.CL | Tue, 10 Jun 2025 02:16:50 UTC | 2025-06-11T01:41:58Z | 排除：撤回，作者需重做 |
| [2506.08364v1](https://arxiv.org/abs/2506.08364v1) | cs.CL | Tue, 10 Jun 2025 02:22:32 UTC | 2025-06-11T01:42:05Z | 排除：抽取因果三元组用于金融/医病专用检索；没有验证普遍因果链或可迁移收益 |
| [2506.08371v1](https://arxiv.org/abs/2506.08371v1) | cs.CL | Tue, 10 Jun 2025 02:35:26 UTC | 2025-06-11T01:42:17Z | PRE 通过、标准审阅：位置分支 logits 对照与退步任务 |
| [2506.08373v1](https://arxiv.org/abs/2506.08373v1) | cs.CL, cs.AI | Tue, 10 Jun 2025 02:37:46 UTC | 2025-06-11T01:42:19Z | PRE 通过、标准审阅：draft 决定有损保留，不是无损投机 |
| [2506.08375v1](https://arxiv.org/abs/2506.08375v1) | cs.CL | Tue, 10 Jun 2025 02:39:55 UTC | 2025-06-11T01:42:22Z | 题摘导航（未进入独立审阅队列） |
| [2506.08379v1](https://arxiv.org/abs/2506.08379v1) | cs.CL, cs.LG, cs.AI | Tue, 10 Jun 2025 02:43:47 UTC | 2025-06-11T01:42:31Z | 题摘导航（未进入独立审阅队列） |
| [2506.08382v1](https://arxiv.org/abs/2506.08382v1) | cs.IR | Tue, 10 Jun 2025 02:46:05 UTC | 2025-06-11T01:42:35Z | 排除：电商个性化购买，不是基础检索器 |
| [2506.08388v1](https://arxiv.org/abs/2506.08388v1) | cs.CL, cs.LG, cs.AI | Tue, 10 Jun 2025 02:53:24 UTC | 2025-06-11T01:42:43Z | PRE 通过、标准审阅：真实答案条件下优化教会学生；06-23 作者博客不是首份论文 |
| [2506.08390v1](https://arxiv.org/abs/2506.08390v1) | cs.AI | Tue, 10 Jun 2025 02:55:13 UTC | 2025-06-11T01:42:46Z | 题摘导航（未进入独立审阅队列） |
| [2506.08391v1](https://arxiv.org/abs/2506.08391v1) | cs.CV | Tue, 10 Jun 2025 02:55:38 UTC | 2025-06-11T01:42:47Z | 题摘导航（未进入独立审阅队列） |
| [2506.08400v1](https://arxiv.org/abs/2506.08400v1) | cs.CL, cs.LG | Tue, 10 Jun 2025 03:15:08 UTC | 2025-06-11T01:43:00Z | 题摘导航（未进入独立审阅队列） |
| [2506.08410v1](https://arxiv.org/abs/2506.08410v1) | cs.CL | Tue, 10 Jun 2025 03:30:10 UTC | 2025-06-11T01:43:15Z | 题摘导航（未进入独立审阅队列） |
| [2506.08427v1](https://arxiv.org/abs/2506.08427v1) | cs.CL | Tue, 10 Jun 2025 04:03:02 UTC | 2025-06-11T01:43:39Z | 排除：已有解释算法的输入路由和界面集成 |
| [2506.08429v1](https://arxiv.org/abs/2506.08429v1) | cs.CV | Tue, 10 Jun 2025 04:04:58 UTC | 2025-06-11T01:43:42Z | 题摘导航（未进入独立审阅队列） |
| [2506.08433v1](https://arxiv.org/abs/2506.08433v1) | cs.CL, cs.LG, cs.DC | Tue, 10 Jun 2025 04:14:19 UTC | 2025-06-11T01:43:48Z | 题摘导航（未进入独立审阅队列） |
| [2506.08436v1](https://arxiv.org/abs/2506.08436v1) | cs.CL, cs.LG | Tue, 10 Jun 2025 04:19:38 UTC | 2025-06-11T01:43:52Z | 日期终态保留：arXiv 公告落窗，ICML 作者终稿公开日未定 |
| [2506.08440v1](https://arxiv.org/abs/2506.08440v1) | cs.AI, cs.RO | Tue, 10 Jun 2025 04:27:49 UTC | 2025-06-11T01:43:58Z | PRE 通过、标准审阅：同任务模拟轨迹的两级优势 |
| [2506.08441v1](https://arxiv.org/abs/2506.08441v1) | cs.LG, cs.AI | Tue, 10 Jun 2025 04:28:11 UTC | 2025-06-11T01:43:59Z | 题摘导航（未进入独立审阅队列） |
| [2506.08446v1](https://arxiv.org/abs/2506.08446v1) | cs.CL, cs.AI | Tue, 10 Jun 2025 04:44:28 UTC | 2025-06-11T01:44:06Z | 排除：数学推理综述，不是新增机制或比较 |
| [2506.08460v1](https://arxiv.org/abs/2506.08460v1) | cs.LG, cs.AI, cs.RO | Tue, 10 Jun 2025 05:36:54 UTC | 2025-06-11T01:44:26Z | 题摘导航（未进入独立审阅队列） |
| [2506.08487v1](https://arxiv.org/abs/2506.08487v1) | cs.CL, cs.AI | Tue, 10 Jun 2025 06:21:09 UTC | 2025-06-11T01:45:10Z | 题摘导航（未进入独立审阅队列） |
| [2506.08496v1](https://arxiv.org/abs/2506.08496v1) | cs.AR | Tue, 10 Jun 2025 06:49:20 UTC | [2025-06-11T01:45:23Z](https://api.datacite.org/dois/10.48550/arxiv.2506.08496) | 独立复核补回：可复用线性核与量化尺度的协同设计，作者仓库早期仅标题；见日报标准审阅。 |
| [2506.08500v1](https://arxiv.org/abs/2506.08500v1) | cs.CL, cs.LG, cs.AI | Tue, 10 Jun 2025 06:52:57 UTC | 2025-06-11T01:45:29Z | PRE 通过、标准审阅：冲突类别与回答义务 |
| [2506.08507v1](https://arxiv.org/abs/2506.08507v1) | cs.LG, cs.AI, cs.MA | Tue, 10 Jun 2025 07:04:25 UTC | 2025-06-11T01:45:39Z | 题摘导航（未进入独立审阅队列） |
| [2506.08512v1](https://arxiv.org/abs/2506.08512v1) | cs.AI, cs.CV | Tue, 10 Jun 2025 07:20:12 UTC | 2025-06-11T01:45:47Z | 排除：组合用于视频时序定位任务，未验证一般对齐机制 |
| [2506.08520v1](https://arxiv.org/abs/2506.08520v1) | cs.CV | Tue, 10 Jun 2025 07:37:41 UTC | 2025-06-11T01:45:58Z | 题摘导航（未进入独立审阅队列） |
| [2506.08524v1](https://arxiv.org/abs/2506.08524v1) | cs.AI, cs.RO | Tue, 10 Jun 2025 07:42:56 UTC | 2025-06-11T01:46:04Z | 题摘导航（未进入独立审阅队列） |
| [2506.08528v1](https://arxiv.org/abs/2506.08528v1) | cs.LG, cs.DC, cs.OS | Tue, 10 Jun 2025 07:46:14 UTC | 2025-06-11T01:46:09Z | PRE 及标准审阅：同函数/同组 worker 定位，不把修复收益归因诊断器 |
| [2506.08543v1](https://arxiv.org/abs/2506.08543v1) | cs.CV | Tue, 10 Jun 2025 08:08:52 UTC | 2025-06-11T01:46:32Z | PRE 及标准审阅：只收逐层 Jacobian SVD 的跨层方向接续，不重报旧稿 |
| [2506.08552v1](https://arxiv.org/abs/2506.08552v1) | cs.CL, cs.AI | Tue, 10 Jun 2025 08:17:16 UTC | 2025-06-11T01:46:44Z | 题摘导航（未进入独立审阅队列） |
| [2506.08591v1](https://arxiv.org/abs/2506.08591v1) | cs.LG, cs.CV | Tue, 10 Jun 2025 08:59:27 UTC | 2025-06-11T01:47:44Z | 题摘导航（未进入独立审阅队列） |
| [2506.08607v1](https://arxiv.org/abs/2506.08607v1) | cs.LG | Tue, 10 Jun 2025 09:16:11 UTC | 2025-06-11T01:48:07Z | 题摘导航（未进入独立审阅队列） |
| [2506.08626v1](https://arxiv.org/abs/2506.08626v1) | cs.IR | Tue, 10 Jun 2025 09:44:03 UTC | 2025-06-11T01:48:40Z | 题摘导航（未进入独立审阅队列） |
| [2506.08652v1](https://arxiv.org/abs/2506.08652v1) | cs.LG, cs.AI | Tue, 10 Jun 2025 10:05:29 UTC | 2025-06-11T01:49:17Z | 排除：非交换组合已有同作者前作；小型固定平面实验不验证非交换或缓存优势 |
| [2506.08681v1](https://arxiv.org/abs/2506.08681v1) | cs.LG | Tue, 10 Jun 2025 10:45:26 UTC | 2025-06-11T01:49:58Z | PRE 通过、标准审阅：截断分布校正与低正则条件 |
| [2506.08686v1](https://arxiv.org/abs/2506.08686v1) | cs.CL | Tue, 10 Jun 2025 10:52:04 UTC | 2025-06-11T01:50:05Z | 题摘导航（未进入独立审阅队列） |
| [2506.08691v1](https://arxiv.org/abs/2506.08691v1) | cs.CV | Tue, 10 Jun 2025 11:02:36 UTC | 2025-06-11T01:50:12Z | 题摘导航（未进入独立审阅队列） |
| [2506.08708v1](https://arxiv.org/abs/2506.08708v1) | cs.AI, cs.CV, cs.RO | Tue, 10 Jun 2025 11:46:06 UTC | 2025-06-11T01:50:38Z | 题摘导航（未进入独立审阅队列） |
| [2506.08727v1](https://arxiv.org/abs/2506.08727v1) | cs.LG, cs.AI | Tue, 10 Jun 2025 12:23:02 UTC | 2025-06-11T01:51:05Z | 题摘导航（未进入独立审阅队列） |
| [2506.08745v1](https://arxiv.org/abs/2506.08745v1) | cs.CL, cs.AI | Tue, 10 Jun 2025 12:40:39 UTC | 2025-06-11T01:51:31Z | 题摘导航（未进入独立审阅队列） |
| [2506.08753v1](https://arxiv.org/abs/2506.08753v1) | cs.CL, cs.AI | Tue, 10 Jun 2025 12:46:26 UTC | 2025-06-11T01:51:42Z | 排除：现有相似度召回示例用于 MultiWOZ 槽位跟踪；没有验证通用上下文机制 |
| [2506.08774v1](https://arxiv.org/abs/2506.08774v1) | cs.AI, cs.IR | Tue, 10 Jun 2025 13:16:26 UTC | 2025-06-11T01:52:12Z | 题摘导航（未进入独立审阅队列） |
| [2506.08785v1](https://arxiv.org/abs/2506.08785v1) | cs.AI, cs.AR | Tue, 10 Jun 2025 13:33:02 UTC | 2025-06-11T01:52:27Z | 题摘导航（未进入独立审阅队列） |
| [2506.08796v1](https://arxiv.org/abs/2506.08796v1) | cs.CV | Tue, 10 Jun 2025 13:44:49 UTC | 2025-06-11T01:52:43Z | 题摘导航（未进入独立审阅队列） |
| [2506.08889v1](https://arxiv.org/abs/2506.08889v1) | cs.LG, cs.AI | Tue, 10 Jun 2025 15:17:26 UTC | 2025-06-11T01:54:57Z | PRE 及标准审阅：解码门控开销与块 kernel 微基准 |
| [2506.08915v1](https://arxiv.org/abs/2506.08915v1) | cs.AI, cs.CV | Tue, 10 Jun 2025 15:41:22 UTC | 2025-06-11T01:55:35Z | 题摘导航（未进入独立审阅队列） |
| [2506.08920v1](https://arxiv.org/abs/2506.08920v1) | cs.CL, cs.LG, cs.AI | Tue, 10 Jun 2025 15:44:19 UTC | 2025-06-11T01:55:42Z | 题摘导航（未进入独立审阅队列） |
| [2506.08927v1](https://arxiv.org/abs/2506.08927v1) | cs.CL, cs.AI, cs.CV | Tue, 10 Jun 2025 15:51:16 UTC | 2025-06-11T01:55:52Z | 题摘导航（未进入独立审阅队列） |
| [2506.08933v1](https://arxiv.org/abs/2506.08933v1) | cs.CV | Tue, 10 Jun 2025 15:59:38 UTC | 2025-06-11T01:56:01Z | 题摘导航（未进入独立审阅队列） |
| [2506.08935v1](https://arxiv.org/abs/2506.08935v1) | cs.CL, cs.LG, cs.AI | Tue, 10 Jun 2025 16:00:12 UTC | 2025-06-11T01:56:04Z | 题摘导航（未进入独立审阅队列） |
| [2506.08938v1](https://arxiv.org/abs/2506.08938v1) | cs.CL | Tue, 10 Jun 2025 16:02:54 UTC | 2025-06-11T01:56:08Z | 题摘导航（未进入独立审阅队列） |
| [2506.08966v1](https://arxiv.org/abs/2506.08966v1) | cs.CL, cs.LG | Tue, 10 Jun 2025 16:37:35 UTC | 2025-06-11T01:56:48Z | 题摘导航（未进入独立审阅队列） |
| [2506.08967v1](https://arxiv.org/abs/2506.08967v1) | cs.CL | Tue, 10 Jun 2025 16:37:39 UTC | 2025-06-11T01:56:50Z | 排除窗外：原始作者中文和英文公告均明确称技术报告 06-10 已发布；06-11 arXiv 公告界不是首公开 |
| [2506.08972v1](https://arxiv.org/abs/2506.08972v1) | cs.CL | Tue, 10 Jun 2025 16:45:29 UTC | 2025-06-11T01:56:57Z | 题摘导航（未进入独立审阅队列） |
| [2506.08989v1](https://arxiv.org/abs/2506.08989v1) | cs.CL, cs.LG | Tue, 10 Jun 2025 17:02:00 UTC | 2025-06-11T01:57:21Z | 题摘导航（未进入独立审阅队列） |
| [2506.09014v1](https://arxiv.org/abs/2506.09014v1) | cs.CL | Tue, 10 Jun 2025 17:42:35 UTC | 2025-06-11T01:57:57Z | 题摘导航（未进入独立审阅队列） |
| [2506.09016v1](https://arxiv.org/abs/2506.09016v1) | cs.LG | Tue, 10 Jun 2025 17:42:42 UTC | 2025-06-11T01:58:00Z | 排除：撤回，实验有 bug |
| [2506.09026v1](https://arxiv.org/abs/2506.09026v1) | cs.CL, cs.LG | Tue, 10 Jun 2025 17:52:42 UTC | 2025-06-11T01:58:15Z | PRE 通过、标准审阅：试验超训练预算生成 |
| [2506.09027v1](https://arxiv.org/abs/2506.09027v1) | cs.LG, cs.AI, cs.CV | Tue, 10 Jun 2025 17:53:29 UTC | 2025-06-11T01:58:16Z | 题摘导航（未进入独立审阅队列） |
| [2506.09033v1](https://arxiv.org/abs/2506.09033v1) | cs.CL, cs.LG, cs.AI | Tue, 10 Jun 2025 17:56:45 UTC | 2025-06-11T01:58:24Z | PRE 通过、标准审阅：外部模型调用费用代理与多轮反馈 |
| [2506.09034v1](https://arxiv.org/abs/2506.09034v1) | cs.LG, cs.AI | Tue, 10 Jun 2025 17:56:53 UTC | 2025-06-11T01:58:26Z | PRE 通过、标准审阅：分开驻留内存、前向次数与估算换算 |
| [2506.09038v1](https://arxiv.org/abs/2506.09038v1) | cs.AI | Tue, 10 Jun 2025 17:57:30 UTC | 2025-06-11T01:58:32Z | PRE 及标准审阅：弃答与正确性分别评价 |
| [2506.09042v1](https://arxiv.org/abs/2506.09042v1) | cs.CV | Tue, 10 Jun 2025 17:58:17 UTC | 2025-06-11T01:58:38Z | 题摘导航（未进入独立审阅队列） |
| [2506.09045v1](https://arxiv.org/abs/2506.09045v1) | cs.CV | Tue, 10 Jun 2025 17:59:02 UTC | 2025-06-11T01:58:43Z | PRE 及标准审阅：幅值代理残差漂移与缓存刷新 |
| [2506.09046v1](https://arxiv.org/abs/2506.09046v1) | cs.LG, cs.AI, cs.MA | Tue, 10 Jun 2025 17:59:21 UTC | 2025-06-11T01:58:44Z | 题摘导航（未进入独立审阅队列） |
| [2506.09048v1](https://arxiv.org/abs/2506.09048v1) | cs.LG | Tue, 10 Jun 2025 17:59:31 UTC | 2025-06-11T01:58:47Z | PRE 通过、标准审阅：单向量高秩反例 |
| [2506.09049v1](https://arxiv.org/abs/2506.09049v1) | cs.AI, cs.CV, cs.RO | Tue, 10 Jun 2025 17:59:44 UTC | 2025-06-11T01:58:49Z | 题摘导航（未进入独立审阅队列） |
| [2506.09050v1](https://arxiv.org/abs/2506.09050v1) | cs.AI | Tue, 10 Jun 2025 17:59:56 UTC | 2025-06-11T01:58:50Z | PRE 通过、标准审阅：独立私有评分和公开反馈预算，作者 06-17 博客是后续 |
| [2506.09113v1](https://arxiv.org/abs/2506.09113v1) | 作者入口 | Tue, 10 Jun 2025 17:56:11 UTC | 2025-06-12T01:39:41.000Z | Seedance 官方首公开 06-11；arXiv 日期跨窗 |
| [2506.09985v1](https://arxiv.org/abs/2506.09985v1) | 作者入口 | Wed, 11 Jun 2025 17:57:09 UTC | 2025-06-12T02:00:33.000Z | Meta 官方首公开 06-11；arXiv 公告界 06-12 |

- [SPEED-RL 当前版本](https://arxiv.org/abs/2506.09016) 明确 withdrawn，说明实验存在未解决错误；不评分，不采用旧 v1 性能。
- [REAL 当前版本](https://arxiv.org/abs/2506.08359) 明确 withdrawn，说明需重做全文；不评分，不采用。
- [Spectral Principal Paths v1](https://arxiv.org/html/2506.08543v1#S4) 有 arXiv admin 文本重叠说明。已对照 [2503.22720v1 §3.2](https://arxiv.org/html/2503.22720v1#S3.SS2)：旧稿用 row-stochastic attention 的特征向量说明表征稳定，不能直接把该分解作为随输入变化的层 Jacobian；新稿 §4.2 Eq.7–12 展开 Jacobian 乘积谱路径，每条路径的贡献同时依赖奇异值和相邻左右奇异向量对齐。§5.2–5.4 只是作者对若干对齐和谱集中诊断，非干预证据或概念天然在输入空间线性存在的证明。可以只对这个新诊断做独立准入，不重报旧稿重叠的 VLM 提示和表示观察。

## 补查与复核停点

| 精确原始版本 | arXiv v1 提交 | DataCite registered | 初筛或处置 |
| --- | --- | --- | --- |
| [2506.08399v1](https://arxiv.org/abs/2506.08399v1) | Tue, 10 Jun 2025 03:13:50 UTC | 2025-06-11T01:42:59Z | PRE 及深入审阅：配对比较不同拒答监督，保留正确拒答与正常放行的反侧。 |
| [2506.08473v1](https://arxiv.org/abs/2506.08473v1) | Tue, 10 Jun 2025 05:59:48 UTC | 2025-06-11T01:44:45Z | PRE 及深入审阅：防御性更新锚定、参考/评审器和任务边界，不授安全不变量。 |
| [2506.08837v1](https://arxiv.org/abs/2506.08837v1) | Tue, 10 Jun 2025 14:23:55 UTC | 2025-06-11T01:53:42Z | PRE 及深入审阅：权限/数据分区，Ch72 已含读侧引用与预构图。 |

题摘导航行只用于重现当时的发现范围，不是未完成研究队列。08543、08399、08119、08123、08164 的实际审阅和结论见[日报 §4](../../12/README.md#4-证据与知识整合)。另外两项已排除：

- [08337v1 §5](https://arxiv.org/html/2506.08337v1#S5) 的强耦合结论不能成立在所述独立噪声上：零漂移、常扩散下，每步差值独立、方差为 `2h`；累计到单位时间为 `N × 2h = 2`，不是趋零。作者的分布矩与 MNIST 样本读数不解决这个耦合问题，不采用强等价或加速。
- [08652v1](https://arxiv.org/html/2506.08652v1) 自引的 [2505.15507v1](https://arxiv.org/html/2505.15507v1) 已给方向变换的非交换组合。新文状态依赖角有设计差异，但固定平面旋转的微型对照（单头、宽度 90、最长 20 字符）没有验证非交换情形或与已有相对位置方案相同条件下的可缓存成本，不据此改变架构选择。
- [09049v1 附录 E](https://arxiv.org/html/2506.09049v1)：模拟器中，符号计划的冷启动监督与 RL-only 训练曲线确有反差；局部轨迹对照不一致，两个层级的训练集、预算和奖励也不同。符号计划训练沿用数据生成验证器，没有独立执行验证；不把这组协议内的 SFT/GRPO 结果作为新的多 Agent 协调机制或跨任务冷启动取舍。

08967 的 [作者中文 README](https://github.com/stepfun-ai/Step-Audio/blob/main/README_CN.md) 和 [作者英文 README](https://github.com/stepfun-ai/Step-Audio/blob/main/README.md) 均注明 06-10 发布技术报告，不将 06-11 arXiv 公告界误作首次公开。

下列保留项不计候选。后续只接收能改变归属的具名原件，不重新遍历月页：

| 精确 ID | 为什么不能采用本日日期 | 重开条件 |
| --- | --- | --- |
| 08018/08022/08027 v1 | arXiv 提交分别在 05-18、05-20、05-30，上界在 06-11；同批递增号不能收紧初次发号前的下界。08022 v2 原字段为 `Wed, 11 Jun 2025 03:54:30 UTC`，正常公告最早是 `2025-06-12T00:00Z`，不当作本窗修订。 | 对应 v1 ID 的官方历史公告，或能证实同族完整机制早于/处于北京 06-11 的带时间作者原件。 |
| 08060/08074 v1 | 06-09 提交在 ET 截点前，下界与 06-11 DOI 登记上界跨日。[08060 作者帖子](https://huggingface.co/posts/codelion/378799954783125) 为 06-13；[08074 作者页](https://www.amazon.science/publications/hierarchical-lexical-graph-for-enhanced-multi-hop-retrieval) 与[后续 KDD 论文](https://doi.org/10.1145/3711896.3737233)不约束 v1 公告日到单日。 | 同上；后发帖子、提交字段和正式发表月份不能替代。 |
| 08210v1 | §3 的匹配生成管线与 §4/Table 3 的层表示对照可以定位，但 [CVF 条目](https://openaccess.thecvf.com/content/CVPR2025/html/Wang_A_Comprehensive_Study_of_Decoder-Only_LLMs_for_Text-to-Image_Generation_CVPR_2025_paper.html) 是同族完整技术正文。CVPR [CFP](https://cvpr.thecvf.com/Conferences/2025/CallForPapers) 写拟提前两周公开 accepted papers，[作者指南](https://cvpr.thecvf.com/Conferences/2025/AuthorGuidelines) 写四周，[会议更新](https://cvpr.thecvf.com/Conferences/2025) 标 06-12 proceedings available；[作者项目](https://research.nvidia.com/labs/cosmos-lab/llm-for-image-gen/) 不给首次公开日。意向政策与发布列表的日期都不能单独给出具名全文首发。 | 具名 CVF 已接收正文的首次公开记录或可定时的当时公开快照；若有较早作者正文并具相同机制，也可证明不归本日。 |
| 08436v1 | §3 联合压缩 QK 与 VO 乘积空间的对照可定位，但 [ICML 主会规则](https://icml.cc/Conferences/2025/AuthorInstructions) 的 06-05 AoE 终稿截止早于当窗、只说明随后公开。精确 [OpenReview PDF](https://openreview.net/pdf?id=hhhcwCgyM1) 可取，forum 返回验证页，公开 notes 请求未获可用公开日期字段；正式会议日期不能推导 OpenReview 首发。 | 同族 OpenReview 的首次公开字段或能与该完整稿件对应的原时点官方公开记录；终稿截止和接受通知单独不足。 |
