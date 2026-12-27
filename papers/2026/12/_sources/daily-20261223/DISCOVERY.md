# Daily 2026-12-23：来源与定点复查

目标为北京时间 2026-12-22；首次检查 2026-12-25 21:06 +08:00。以下是该窗的工作记录，不能用于其他日期的覆盖判断。未使用 arXiv Catchup，未触碰混元暂停来源或例行扫描 Weekly 来源。

## arXiv 日期、实际范围与停止点

官方 `recent?show=2000` 页的 `Tue, 22 Dec 2026` 是同日登榜区块，不能当作版本提交时刻。按 `cs.CL/LG/DC/AI` 及多模态和系统补检主题检索：基座学习、分词/长上下文、后训练和并行；推理 KV、调度、量化、编译和 kernel；多模态、世界模型与 VLA；Agent 工具、规划、RAG、记忆和协作。用 KV、prefix、indexer、scheduler、admission、runtime、quantization、kernel，及 memory/workflow、reachability、embodied、predictive state 等近义词定位后，另对标题线索作有界人读补检。只对可能改变机制或证据的问题进入题摘，按基础 arXiv ID 去重；未把宽榜变成逐篇审阅。区块索引是当次拉取的显示次序，`首项—末项` 保留到下一日期标题前。

| 分类官方页 | 当日页面登记数量／显示索引 | 首项—末项 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/list/cs.CL/recent?show=2000) | 251／375–625 | 2612.35527—2604.16426 |
| [cs.LG](https://arxiv.org/list/cs.LG/recent?show=2000) | 564／667–1230 | 2612.35519—2507.20414 |
| [cs.DC](https://arxiv.org/list/cs.DC/recent?show=2000) | 72／105–176 | 2612.35280—2612.31379 |
| [cs.AI](https://arxiv.org/list/cs.AI/recent?show=2000) | 561／780–1340 | 2612.35479—2612.31368 |
| [cs.CV](https://arxiv.org/list/cs.CV/recent?show=2000) | 477／524–1000 | 2612.35528—2612.31430 |
| [cs.RO](https://arxiv.org/list/cs.RO/recent?show=2000) | 196／295–490 | 2612.35514—2610.02515 |
| [cs.AR](https://arxiv.org/list/cs.AR/recent?show=2000) | 31／61–91 | 2612.34975—2612.31832 |
| [cs.PL](https://arxiv.org/list/cs.PL/recent?show=2000) | 12／28–39 | 2612.34958—2612.31406 |
| [cs.OS](https://arxiv.org/list/cs.OS/recent?show=2000) | 16／13–28 | 2612.34356—2612.31901 |
| [cs.PF](https://arxiv.org/list/cs.PF/recent?show=2000) | 12／28–39 | 2612.33685—2612.31406 |
| [cs.IR](https://arxiv.org/list/cs.IR/recent?show=2000) | 47／67–113 | 2612.35420—2612.31527 |
| [cs.MA](https://arxiv.org/list/cs.MA/recent?show=2000) | 37／53–89 | 2612.35473—2612.31596 |

`recent` 可证明当日 New/Cross 登榜，不恢复独立 Replacement 段；较早基础 ID 的跨列不改首次归属。`list/.../new?date=2026-12-22` 参数无效，12-25 检查时标题仍为 Friday 25；`export.arxiv.org/list/cs.CL/new?show=2000` 头为 Thursday 24；[Web Archive](https://web.archive.org/web/20261222id_/https://arxiv.org/list/cs.CL/new?show=2000) 显示未存档；官方 Atom 端将 `lastUpdatedDate` 区间请求重写成 `submittedDate`，该结果参数不能作版本公开证据。

恢复替代线索：在官方 [arXivRaw ListRecords（cs.CL 示例）](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2026-12-22&until=2026-12-22&metadataPrefix=arXivRaw&set=cs%3Acs%3ACL) 用 `from=until=2026-12-22`、`set=cs:cs:<classification>` 扫上表 12 类，无分页 token；按[冬季公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)核 12-18 19Z 到 12-21 19Z 的 v2+ 提交和显式通知。按 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 顺序，各回 405/953/101/904/690/288/42/19/18/21/65/61 条 metadata；其中有 158/377/30/345/206/88/13/7/2/9/19/25 条有这一可能提交区间的 v2+。数字是未跨类去重的线索，不是修订或论文数量。按题录说明中的撤回/纠错/实质改判语义针对性补核，不把宽清单全量送审。[官方 OAI 规范](https://info.arxiv.org/help/oa/index.html#datestamps)声明 datestamp 是该**最新 metadata** 记录最后修改日，可能因管理、书目更新且后续版本覆盖，不能证明版本何日公开；`arXivRaw` version date 是提交时刻。两者不能推出本窗 Replacement 完备，需带明确日榜标题的同期 `new` Replacement 段或等价的版本关联公告证据。

### 撤回及纠错（不重新归档日期）

- [2606.00997v2](https://arxiv.org/abs/2606.00997v2) 与 [2606.17175v2](https://arxiv.org/abs/2606.17175v2)：原件均有作者撤回 banner，因与先前发表工作重叠。定点撤销 [06-03](../../../06/03/README.md)、[06-18](../../../06/18/README.md) 的采纳以及 Ch24 对这些确版的依赖；06-02 未采纳的历史记录不升级。
- [2611.05036v2](https://arxiv.org/abs/2611.05036v2) 和 [2610.17953v2](https://arxiv.org/abs/2610.17953v2)：计算错误待进一步核验而撤回；前者定点解除 [11-05](../../../11/05/README.md) 和 Ch27 对训练图/重放及实验的唯一依赖，后者在 Books 和 Report README 未发现采用。
- [2605.04346v2](https://arxiv.org/abs/2605.04346v2)：作者撤回并纠正准确率归因（readout 是混杂，匹配比较不支持好的内存/时间宣称）。不混同相邻 ID `2605.04356`；定点处理 [05-07](../../../05/07/README.md) 和 Ch28，保独立工作。
- [2610.36807v2](https://arxiv.org/abs/2610.36807v2) 因评估/实现管线技术不一致撤回；[2602.03986v3](https://arxiv.org/abs/2602.03986v3) 因上界及收缩理论需更正而撤回，两项均未发现现有采用。本窗不将任何撤回版本评分、入书或记为确定窗内事件，不以旧版本绕过撤回。
- `recent` 上可见的后来状态：[2612.33863v2](https://arxiv.org/abs/2612.33863v2) 已撤回，原 v1 是一般时间序列且未进入证据；[2612.32776v2](https://arxiv.org/abs/2612.32776v2) 只纠正摘要两个句子之间的空格，PDF 不变；[2612.32598v2](https://arxiv.org/abs/2612.32598v2) 改写文字与一个 Table 2 注释的 count，作者明确结果不变。后两项 v2 提交时间分别 `12-22 08:50:42Z`／`12-22 05:40:00Z`，都晚于当日公告，不代替 exact-v1。将来若计数更正实质改变采用命题，只复开相关原件。

## 首批筛选与校准范围

- 拟入并独立校准通过：OpenAI safety cases 更新、Qwen Code 0.31.0，以及 [FolioKV](https://arxiv.org/abs/2612.34721v1)、[TreeChunk](https://arxiv.org/abs/2612.35191v1)、[Compiled LLM-Wikis](https://arxiv.org/abs/2612.35420v1)、[VLA failure detection](https://arxiv.org/abs/2612.35168v1)。[MemVista](https://arxiv.org/abs/2612.34311v1)经校准补入标准审阅：固定下游、同长度/容量和盲交换，允许检查记忆选择与消费策略分责；只谈受限读出与预算，不把推荐任务结论迁移到所有 Agent。
- 校准同意排除 [MedRoAM](https://arxiv.org/abs/2612.34548v1) 的临床 rollout/药理干预应用：干预动机及验证为受限临床设置，无通用模型证据。Kimi Code 12-22 canary 定点核 [CLI](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.11.0-canary.20261222020259-000d295) 与 [Desktop](https://github.com/MoonshotAI/kimi-code/releases/tag/kimi-code-desktop%401.8.0-canary.20261222081704-f36086c)，分别仅回灌前窗 hotfix 和打包，未见新合同。Kimi [K3.2 Flash 博文](https://www.kimi.com/en/blog/kimi-k3-2-flash) 12-22 和 [Code 模型公告](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html) 12-21 是不同公开事件；12-22 文的新价格、对照表和同提示三 checkpoint 演示不隔离训练机制或系统速度，角色拆分未作配对比较，API/权重是将来时，故不纳候选或迁移首次上线日。
- [Google Shopping 博客](https://research.google/blog/embedding-free-topic-discovery-in-google-shopping/) 由 RSS 12-22 15:57:40Z 归本窗，所述离散文本聚类和 DP 保护不是首次公开：[2026 论文](https://arxiv.org/abs/2610.28797)、[2025 论文](https://arxiv.org/abs/2506.04681)。只评该博客额外公开的部署范围与适用条件，不重复移动论文归属。
- 机构代表性排除：[OpenAI Office in Canada](https://openai.com/index/opening-an-openai-office-in-canada/) 为运营事件；[Anthropic Dark Matter](https://www.anthropic.com/research/will-claude-discover-dark-matter) 是暂缓科学应用；[Claude Code 2.1.355](https://github.com/anthropics/claude-code/releases/tag/v2.1.355) 公开正文只写例行稳定性修补，2.1.354 的模型接入不重列同家族已有的模型公开，[官方 5.6 公告](https://www.anthropic.com/news/claude-opus-5-6)来自前一窗；[DeepMind 实时 Agent 监督](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) 原文 `datePublished=2026-12-21T14:00:00+00:00`；MiniMax 12-22 EDA 公告是业务合作声明，未给新的模型/系统机制或实验对照。
- arXiv 代表性排除：[QMemBench](https://arxiv.org/abs/2612.33267v1) 面向个性化电商的任务集，不以主题近似代替通用记忆增量；[医疗图文任务](https://arxiv.org/abs/2612.32104v1) 为特定语种影像数据构造；[多模态医疗诊断](https://arxiv.org/abs/2612.34423v1) 为专门临床验证。较旧跨列仅作为发现线索，如 [2604.16426](https://arxiv.org/abs/2604.16426) 不当本窗首次发表计数。安全敏感条目不展开可复用的攻击流程或漏洞复现。
- [An Anatomy of Agent-Specific Bugs](https://arxiv.org/abs/2612.32710v1) 按合并修复回溯故障阶段，确有“输出链易静默失败、工具边界易显式报错”的样本差异；来源仅是 6 个框架 303 个已被修复/可见的 bug，不能把修复样本拓为实际失败人口或策略效力，没有对照足以改变既有端到端可观测性设计。记录为代表性排除；[Agent-based Economic Models](https://arxiv.org/abs/2612.34836v1) 的状态编排针对经济仿真，不提供 LLM Agent 的规划/提交证据。
