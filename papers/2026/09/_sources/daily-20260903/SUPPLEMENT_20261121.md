# 2026-09-03 Daily：北京时间 09-02 增量来源检查和证据定位

2026-11-21 北京时间执行；只补 09-02 自然日，不重跑原 531/875 身份集合、不扫描周频。原 README 基线 Git blob `47f3edc37b2d64e8740930bcbc2f9faa1a87fb66`；工作前与 index 同一正文。原 54 行、原窗口和有效证据继续有效。月份和相邻日报只作定点查去重、日期或 Books 已有覆盖，非全量复审。下列覆盖的是本项目主题切片，不是全站或全学科召回。

## 机构日频

| 来源 | 本窗实际入口及停止位置 | 结果／限制 |
| --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1421 items；UTC Sep 1 16:00 ≤ pubDate < Sep 2 16:00，命中 [AI-native companies](https://openai.com/index/ai-native-company-workflows)（BJT 01:00）、[ATV 个案](https://openai.com/index/atv-big-air-tour)（20:00）。 | 已检查。前者传授团队流程、持续上下文与采用方法，没有新增执行语义或可比系统试验；后者业务活动案例。原 Astra 安全行不重计。|
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 可见卡及初始内嵌研究条目日期；相关结构化公开日期扫到 08-31，09-04 的 Science 不属于本窗。 | 已检查所取研究索引，未确认窗内新技术条目；非全站保证。 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 初次快照 100 条 [Agentic Video](https://deepmind.google/blog/introducing-agentic-video-in-gemini/) 在 BJT 01:08:51；[官方正文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini/)及前一日报同链。复取 RSS 返回长度不同的当前快照，不用其空匹配否定初次事件。[Google Research RSS](https://research.google/blog/rss/) 100 条独立同窗只有甲烷遥感。 | 已检查该入口证据；Agentic Video 已在 [09-02 Daily](../../02/README.md#4-证据与知识整合)落到 Ch23；遥感不在项目范围。原 Google 两个未有稳定首公开日期的目录缺口不靠 RSS 清除。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 可取页面但未得到 09-02 的有序 publication 水位；官方 [AI Blog](https://ai.meta.com/blog/)可见的最近相关条目已在 07-27/07-09。 | 受限：Blog 是产品/研究混合选列，不能代表 Research 完整目录；有日期的 Research 旧索引/原始发布详情才能补缺，不宣称零命中。 |
| SRC-QWEN | [旧站](https://qwenlm.github.io/) 明示迁到 [官方研究页](https://qwen.ai/research)；本次返回应用壳，未稳定恢复历史时间轴。[Qwen Code 作者 Registry](https://registry.npmjs.org/@qwen-code%2Fqwen-code) 09-01–03 UTC 的切片只有 09-03 11:53:52.432Z 的 0.23.0。 | 受限：npm 无当日制品不替代模型目录；[Qwen-Drive-1.0](https://arxiv.org/html/2609.00111v1) 已由 [09-02 Daily](../../02/README.md)处理，同源不重计。需要可定日期的官方发布历史索引。 |
| SRC-DEEPSEEK | [官网 News](https://www.deepseek.com/en/news/)主题列表从下一条更晚的 V4.1 Flash（09-10）回到 V4 preview（04-24），覆盖目标前后。 | 已检查已列主线公告，没有新增窗内条目。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)显式日期列表顶部 2025-11-07；[官方 npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code) UTC 时间切片 0.40.0 为 05:58:56.966、0.40.1 为 09:20:41.955；查 [0.40.1 release](https://github.com/MoonshotAI/kimi-code/releases/tag/@moonshot-ai/kimi-code@0.40.1) head `0d45ddd` 的唯一变更 #3469。 | 已检查，0.40.0 原已有；0.40.1 只是 kimi-cli 迁移提示显示条件，不改变现有本窗 guard 的模式和覆盖边界、不另计。 |
| SRC-TENCENT-HUNYUAN | 本补窗未访问。原 09-03 已留官方 Research 「全部」只可见 9 行、顶部 Aug28 的受阻记录；增量线程此前已有平台访问停止。 | 受阻并维持停止。不复访、不改道、不用空结果证明无更新。后续只接可提供的官方带日期清单或原文。 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)可见当前研究片段日期至 08-26、08-14；[官方发布说明](https://docs.z.ai/release-notes/new-released)页面恢复到 08-26/08-18 条目，均无 09-02。 | 已检查可定日期入口，未将媒体文件创建／页面更新当论文日期。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[公开论文](https://seed.bytedance.com/en/public_papers)本页日期 09-19 → 09-01 HarnessDev → 08-31 → 08-26；读主题分栏入口及 09-01 的唯一该日相邻条目，定点打开 [作者联合正文](https://self-developing-agents.github.io/)及 arXiv cs.SE 官方日页中的 exact-v1。 | 已检查；[HarnessDev](https://arxiv.org/html/2609.01437v1) 09-02 论文与 09-01 作者项目页/Seed 同日期核心披露属同家族，由 [09-02 Daily](../../02/README.md)接手。非新增 release 或本窗修订。 |
| SRC-BAIDU-ERNIE | [旧博客路径](https://ernie.baidu.com/blog/zh/)当前导航到 [Research 发布归档](https://ernie.baidu.com/research/)，完整可见研究时间条目从 Nov 11/Nov 9/Nov 5 接 May 9/Apr 30；不将更新页 banner 当另一条研究。 | 已检查列出的技术公告，未确认窗内条目。 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/) Paper 八条顶部 MOPD 06-29；Blog 当前 15 项，列表不直接给日期，已有报告 MiMo Code v0.1.14 继续保留本轮原评分、不重跑 artifact。 | 部分受限，不把无日期列表当作覆盖。当日若有实际新论文/Blog，需带 first-public 日期的官网详情或可用历史索引。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)可见研究时间从 10-19 跨到 08-13；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)最早可见按日 09-19 开源 harness、另有 09-22 testbed。 | 已检查这两个日期水位，不把晚出的 harness 条目倒算进 09-02。 |

## 日期与去重

[初始发现](DISCOVERY_20261121.md)保存 12 分类的 New/Cross/Replacement 分母与停止位置。按官方 day label 和分类分组复核精确身份：下面的五项均见 `Wed, 02 Sep 2026` 的 **New submissions**；版本日期写到天，不将 DOI 登记、网页构建或历史提交解释为实际公告时分秒。关系字段 `data.relationships.client.data.id=arxiv.content`，精确登记状态 `findable` 与时间只作日页佐证。作者项目、数据及包 artifact 是不同事件，去重只合并同一论点／事件。

| 精确身份 | 官方公告位置 | DataCite v1 Submitted UTC（仅提交） | Registered UTC（仅登记） |
| --- | --- | --- | --- |
| [2609.00002v1 / HyperWorld](https://api.datacite.org/dois/10.48550/arXiv.2609.00002) | [cs.AI New](https://arxiv.org/catchup?subject=cs.AI&date=2026-09-02#2609.00002) | 06-12 06:55:01 | 09-02 02:08:22 |
| [2609.00048v1 / GUI-CC](https://api.datacite.org/dois/10.48550/arXiv.2609.00048) | [cs.CL New](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-02#2609.00048) | 08-30 05:19:43 | 09-02 02:09:37 |
| [2609.00610v1 / Streaming4D](https://api.datacite.org/dois/10.48550/arXiv.2609.00610) | [cs.CV New](https://arxiv.org/catchup?subject=cs.CV&date=2026-09-02#2609.00610) | 09-01 02:49:45 | 09-02 02:25:46 |
| [2609.00857v1 / LEAP](https://api.datacite.org/dois/10.48550/arXiv.2609.00857) | [cs.AR New](https://arxiv.org/catchup?subject=cs.AR&date=2026-09-02#2609.00857) | 09-01 07:55:45 | 09-02 02:33:09 |
| [2609.01600v1 / CordisBench](https://api.datacite.org/dois/10.48550/arXiv.2609.01600) | [cs.CL New](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-02#2609.01600) | 09-01 17:59:13 | 09-02 02:54:14 |

HyperWorld 的 [09-02 Daily 原 §5](../../02/README.md#5-缺口与下一步)只是六月提交/九月公告待厘清记录，不是旧候选或有效的当时拒绝依据；本次确认两字段不矛盾。GUI-CC [08-29 README 快照](https://github.com/Fu-Fu-Fu-Fu/GUI-CC/blob/2430afe8deaee33d32c9d1669a8faf18d31e089d/README.md)和 [dataset metadata](https://huggingface.co/api/datasets/minuzero/GUI-CC) 指向评估运行器/数据制品，不是作者论文结果章节；CordisBench [08-25 initial public release](https://github.com/sileod/cordis-bench/commit/290d6b4a652516de1684f370e2763a53d9cc473d)与 [固定 Dataset card](https://huggingface.co/datasets/sileod/cordis-bench/blob/a67fcd3e5d15a8160c7ba002ea665f45215c631d/README.md)同理是有版本的工具、结果汇总与数据来源，并非 09-02 论文正文。此处确认的是论文公告，未把已知早期 artifact 称作 09-02 新制品。Streaming4D v2 由 abs/DOI 记录为 09-10/11 的后续事件，不移入本次。

HarnessDev 的 [09-02 arXiv New](https://arxiv.org/catchup?subject=cs.SE&date=2026-09-02#2609.01437)与 [DOI](https://api.datacite.org/dois/10.48550/arXiv.2609.01437)登记 09-02T02:49:53Z 支持论文当日公告；作者项目 09-01 已完整披露独立执行者、开发反馈与外部留出对照的核心结论，Seed 目录同日期，并由前一日报对真实首公开完成该次审阅。本次只补来源关系，不重评分。

旧日期异常的另一个同家族 [2609.00351v1](https://arxiv.org/abs/2609.00351v1)：[cs.CL 09-02 New](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-02#2609.00351)与 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2609.00351) `arxiv.content/findable` 登记 09-02T02:18:14Z 一致；05-29T13:53:03Z 只用于 v1 提交。但作者仓库公版提交元数据标 05-31T21:51:57Z，实验室有与论文核心相同的无日期介绍；这与 HyperWorld 单一提交日异常不同，不能将已核的 arXiv 公告直接当首次公开。终态保留：待带日期的作者首发说明或实验室归档说明先前公开了什么；仅定点重开归属，不研究攻击制备、复现或规避内容，不进入本日表或 Books。

## 贡献筛选和版本变化

只在约定主题浏览可能产生增量的相关标题，读拟入选／含糊项完整题摘，按 arXiv 家族合并跨类，不把 12 个宽列表加工成待逐篇审阅队列。正样本 GUI-CC 的参考动作与在线 loop 分离、CordisBench 的被影响依赖集合与实际清理结果分责；OpenAI 企业案例和 Google 已处理同事件作代表性范围/去重负样本，随后检查关系相近的 4D、近存与修订。主题相邻排除 [2609.00996v1](https://arxiv.org/abs/2609.00996v1)：完整题摘解决个性化视频推荐系统如何取用户行为证据，不支持当窗通用 RAG、预训练或 Agent 机制；[谷歌甲烷遥感](https://research.google/blog/mapping-global-methane-emissions-from-space-with-deep-learning/) 属应用科学，未推进本仓主线。

按 [cs.CL 09-02 Replacement](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-02)及 [cs.LG 09-02 Replacement](https://arxiv.org/catchup?subject=cs.LG&date=2026-09-02) 与 abs 最后修订条目锁定 v3/v5/v2；只在确有结论边界的新增章节深入，未全版对比。

- [MineDraft v3](https://arxiv.org/html/2603.18016v3)：v3 的作者 Comments 是 ICML 接收，核心规划／批间 drafting/verification 流水化、vLLM 插件及 §5 至 §6 同关键章节定位和对照；abs 相对 v2 的唯一正文变化是方法名改为 LaTeX 宏。不从会期、accept 标签或版本号推断新实现、兼容性或性能边界，未入表。
- [WorldEvolver v2](https://arxiv.org/html/2606.30639v2)：v1 已 [07-01 Daily](../../../07/01/README.md)处理，本日有真实的新记忆重置控制、预测与执行落差和强基线区间；范围仅 §4.4 表 3–4／图 6，不重投 v1 或周频。
- [Beyond Tokens v3](https://arxiv.org/html/2602.03708v3)：从 v2 目录定点到 v3 §6.1–6.2 与 A.1，标签噪声对质量、时延及 TPS 产生相反读数，比仅说明“有近义样本”更有资格限定选择。应保留 exact target sampling 与近似验收差别。其附录 A.1 的“56.5%”分母是判作近义的 9,396 对样本而非全部 20,496 对，裁决器也不是逻辑真值；数字不进入性能主结论。
- [KV Offloading v5](https://arxiv.org/html/2604.08426v5)：v4 目录缺 K/L。K 仅观察不同家族的长程任务差异，无法隔离结构；L 在既有 YAKV 读取中固定 landmarks 后实测量化位置，得到局部负结果，才作为本次修订的主判断。不能推断实际带宽/时延收益或任意硬件都应用 post-RoPE。

精确位置、实际采用边界和 Books 已有覆盖／落点以 [本日报 §4](../../03/README.md#4-证据与知识整合)为准。所有新增原件为作者报告，未执行仓库、重放测试、复现性能或查证生产安全。

独立终审补核：[Qwen 日期目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)确含 41 条，按 `extra.date` 从 08-26 20:30 到 09-03 08:00／10:00 跨过 09-02，给出精选模型目录水位，不扩展至其他来源。GUI-CC 的 08-29 固定 README 已描述两轨道、四个指标及代表性错误；补窗采用同一探测 Agent 的正文比较，不把早期评测定义算作新发现。CordisBench 的[较早固定结果 README](https://raw.githubusercontent.com/sileod/cordis-bench/290d6b4a652516de1684f370e2763a53d9cc473d/results/README.md)已公开支撑论文表图的分项报告，补窗采用正文明确的有限状态语义、合法撤除顺序适用条件以及与固定 Cordis 的实际观察一致性说明，不把数据、报告和论文重复计分。
