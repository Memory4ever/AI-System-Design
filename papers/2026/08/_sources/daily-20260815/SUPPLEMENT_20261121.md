# 2026-08-15 Daily：增量补查的证据与续点

执行：2026-11-21，Asia/Shanghai。原稿已[冻结](baseline-before-supplement-20261121.md)；仅补北京时间 08-14。论文的[主题、范围、日期字段与停止段](DISCOVERY_20261121.md)单独保存，候选受支持的结论以[当前日报](../../15/README.md)为准。

## 机构原发布与排除校准

| 来源 | 实际入口与日期边界 | 结果／约束 |
| --- | --- | --- |
| OpenAI | [Research](https://openai.com/research/)、[官方 RSS](https://openai.com/news/rss.xml)按 BJT 08-12～16 日期；最近主题两条 08-13 10:00Z / 11:00Z | Ultrafast Preview、GPT-5.6 builder guide 原字段→08-13 BJT，不搬入；09:00Z 任命不是系统研究。此项只是本窗查漏，不重审 08-13 |
| Anthropic | [Research](https://www.anthropic.com/research)、[Institute](https://www.anthropic.com/institute)、[Multiagent 原页](https://www.anthropic.com/research/multiagent-systems)；当前 HTML 主 `datePublished=2026-08-13T00:00:00.000Z` 与同字符串 `article:published_time`，可见日期为 08-13；`dateModified=2026-10-23T20:56:21.000Z` | 与上一日冻结的窗口不决线索定点核。机器字段很可能是日期归一化，同一 HTML 内字段相同不构成独立发布时间证据；不造实际首发时刻。未重审攻击案例。只有创作者可信时刻及当时可用的防御性证据支持单独重开 |
| Google | [DeepMind Research](https://deepmind.google/research/)、[Google Research Pubs](https://research.google/pubs/)、[卡目录](https://deepmind.google/models/model-cards/) 3.6→3.7→3.5 Audio；[主官文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-3-7-flash/) `datePublished=2026-08-13T17:00:00+00:00`，`dateModified=2026-08-13T21:09:26.740954+00:00` | **落补窗但未准入。** [卡 §Model Information](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-7-Flash-Model-Card.pdf)明说沿用 3.6，未披露新算法，可调 thinking/输入出力配置并非新机制；[API Changelog](https://aistudio.google.com/docs/changelog)将 08-13 本地 GA 与 09-01 agentic video API 发布分列，不能倒灌功能。[Eval Methodology](https://storage.googleapis.com/deepmind-media/gemini/gemini_3-7_flash_model_evaluation.pdf) 的 DeepSWE 3.7 自算和 3.6 外部榜不具备独立相同 harness 的换型归因。若以后取得同条件 3.7 发版增量的可核原件，再重开；不是本窗待日期项 |
| Meta | [Research](https://ai.meta.com/research/)、[Blog](https://ai.meta.com/blog/)页面及官方域 08-13/14/15 模型架构、训练、推理查询 | 未恢复完整 08-14 历史目录，搜索结果不可做零漏证据 |
| Qwen | [官站](https://qwenlm.github.io/)、[作者仓 News](https://github.com/QwenLM/Qwen3.8#news)、[27B 当日树](https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0)和 [HF commit 记录](https://huggingface.co/api/models/Qwen/Qwen3.8-27B/commits/main)；前者 08-12 2.4T-A95B、08-14 27B | 首批校准通过：以日级作者宣布开放为证；HF 上传 08-13 08:23:30Z 仅制品预置，不提前公开日。同日固定 SHA 包含 LICENSE、18 个分片、index、视觉/视频配置和模板，不用后续文档给当日后端支持背书 |
| DeepSeek | [官网](https://www.deepseek.com/)、[官方新闻](https://api-docs.deepseek.com/news/)、[官方 V4-Pro 发版](https://api-docs.deepseek.com/zh-cn/news/news260813/)关键词及日期近邻 | 已知变化是作者所列 08-13 条目，不混入本日；未找到同日新事件 |
| Kimi | [Platform Blog](https://platform.kimi.com/blog)、[作者仓入口](https://github.com/MoonshotAI)及 [Kimi Code 官方 changelog](https://moonshotai.github.io/kimi-code/en/release-notes/changelog.html#_0-36-1-2026-08-14) | `0.36.1` 展示日期为 08-14，默认关闭的自动标题、界面和未披露修复不准入；`0.36.0` 展示 08-13，不扩池。Blog 历史完整索引仍未恢复 |
| Hunyuan | 保留既有停止及旧日报证据；未重试 Dynamic Research 入口、未换路径/代理、未委派绕行 | 不能宣布 08-14 主入口完整。仅授权恢复后使用可靠同日清单，不以仓库存在代替当时论文目录 |
| Z.ai | [Research](https://www.zhipuai.cn/zh/research)本窗匹配 `2026-08-14T06:00:00Z`，日期近邻的其他字段是后续条目或机器更新；[release notes](https://docs.z.ai/release-notes/new-released)可见 08-18、08-26 邻近更新 | 原 GLM 正式候选原样保留；不因页面后改、标题安全措辞或局部毫秒更新字段重记事件 |
| Seed | [Research](https://seed.bytedance.com/en/research)、[Publications](https://seed.bytedance.com/en/public_papers)日期列表 08-12 与 08-18 夹住补窗；作者域限定视频/基础模型、分布式训练与 Agent | 该可见目录区段无补窗新增条目；没有扫描 Science 批次 |
| ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓 releases](https://github.com/PaddlePaddle/ERNIE/releases)和 08-14 技术主题搜索 | 近期发布卡未恢复完整历史日期段；不以各种其他 PaddlePaddle repo 命中充数 |
| MiMo | [官方站 Paper/Blog](https://mimo.xiaomi.com/)、[Github 官方组织](https://github.com/XiaomiMiMo)和 [MiMo Releases](https://github.com/XiaomiMiMo/MiMo/releases)、日期定点的模型、后训练/Agent 补检 | 当前索引前端未恢复补窗的连续历史；没有确认候选，不写零命中 |
| MiniMax | [English Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimax.cn/blog)、[Agent Tech Blog](https://code.minimax.io/docs/techblog)；中英 Music 3.0 同字段 `2026-08-13T13:33:59.000Z` | Music 3.0 已按上一原滚动窗覆盖，不重计；当日查漏无另一个主题事件 |

辅助查询限定 `after:2026-08-12 before:2026-08-16`、表中官方域及模型/架构、训练、推理、工具/Agent 同义表达，另用确切事件题名和官网当前邻近字段回读；搜索输出不作为发布日期或零命中的证明。未获机构 08-14 完整日期段时，不无限扫描目录；可接受该机构明确带日期归档或 creator-primary 原材料的有界补段。

## 论文筛选与日期保留

- [发现原字段记录](DISCOVERY_20261121.md)先扣相邻冻结原稿 38 个已审 arXiv 精确 v1；不得因为它们同样在补窗归属日而再评分。已取得证据的新增候选入正文 §3/§4。
- 代表性明确排除：`2608.12671v1` 全文摘要明确只是现有 transformer/circuit complexity 结果导览，不提供机制或反证的新增命题；不能用同一理由排除有新 C-RASP 精确表征/可判定算法的 `2608.13433v1`。领域应用 `2608.13455` 仅限视网膜影像生成效用、`2608.13518` 仅限心脏术后预测，不承载通用模型系统增量。`2608.13069v1` 不审或输出规避性做法；本日未据其断言安全能力。
- 其他贡献排除：`2608.13076v1` SPADE §III/Alg. 1 是普通 speculative decoding 的 edge/cloud 放置，每个 draft batch 仍须云验证；作者“零损失”概括与 Table I 4.45→4.38 不同，未提供新调度或有约束的网络优势。`2608.13456v1` 把关系状态、动作、转移、效用统一定义，识别性部分仍以既有理论和概念组织为主。`2608.13258v1` 固定设置下的小规模自我报告稳定性没有建立新的模型组件/评价识别边界。`2608.13129v1` 的数值框架重组与题库评价不修正本项目已有表示/过程分工；`2608.13048v1` 替换分类归因算子，但任务分数未识别因果忠实性。`2608.13420v1` 是已有 SLM 做端侧路由和会话记忆的领域原型；`2608.12877v1` 把证据拆解、查引用和重试串到两个任务，缺执行机制的新证据；`2608.13028v1` 主要改交接行为的数据与生成/编辑组合，不采物理安全主张。
- 其他范围排除：`2608.12828v1` 的 sliced-OT 研究一般有限时域动态系统控制，不是基础模型去噪；`2608.13505v1` 主要科学用途按项目阶段暂缓。`2608.13031v1` 是交通视频挑战、`2608.13472v1` 是以 LLM 做电路设计，未提供独立于领域效用的通用模型机制。安全材料只记录防御和对照边界；`2608.13069v1` 聚焦行为重编程，`2608.13453v1` 聚焦对抗纹理，不读或传播攻击/规避实现。
- 早提交但不能唯一界定 arXiv 公告日：`2608.12323v1`（Agent 合规）、`2608.12333v1`（视觉语言跨语绑定）、`2608.12387v1`（查询时序）、`2608.12419v1`（LoKiFormer）、`2608.12428v1`（MindMemOS）、`2608.12435v1`（MARCH）、`2608.12447v1`（residual stream 诊断）。[逐项原字段](DISCOVERY_20261121.md)。具名官方/作者检索未恢复消解区间的首发依据，仓库活动不证明论文正文已公开，不能把同一 DOI 登记批次强归这些较早 v1。`2608.12338v1` 仅 Text-to-SQL 特定错误与 schema 映射，处置无需等待日期。
- 晚登记但真实公开归日不明：`2608.13624v1`（音频公平性）、`2608.14728v1`（Tail-Aware OPD），以及较后登记的 `2608.21417v1`、`2608.28644v1` 仅保身份线索；具体 [日期上下界材料](DISCOVERY_20261121.md#首轮后的定点漏检与跨日日期)。这些与早提交项均不进当日候选/Books，只有恢复官方公告身份或有可靠归日的作者首发正文局部重开。
- 版本信号：轻量核本次目标 v1 官方当前题摘和提交历史。 `12652` v2 §8.4/Table 8 的纠错撤销唯一名义阳性，不撤回论文、不重新归属。`12974` 以独立 v1 评论和原论文的受限对照判断，不写成原论文的撤回。`13127`、`13552`、`12921`、`13037`、`13200` 的 v2 字段是修订提交，未恢复本窗公开，也未采用 v2 内容。`13520` 的 TeX 标题日期是动态排版值，其 exact-v1 日期由官方提交与 DOI 同日包络确定。
- 补查作者停止写入：有界的 7 组主题/12 分类、机构项、具名排除与可核正面证据已处理，状态保留进行中等待独立终审。2 处 Books 实际写后已通过，不新增所有权；历史保留项不会变成积极证据或覆盖证明。

## Qwen Code 回放保留的终审补查

只核 [夜间制品](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.11-nightly.20260814.45c2e73080)里 [#8905](https://github.com/QwenLM/qwen-code/pull/8905) 的回放行为；此具名 PR 先于相关制品公开，日期按可取得的发布制品而非 PR 创建时间。npm 元数据 `time` 精确原字段与[作者 tag 目录](https://github.com/QwenLM/qwen-code/tags)比较如下。

| npm 版本 | 原始 UTC | 同一增长实现 |
| --- | --- | --- |
| `0.21.10-nightly.20260812.a64d1291d2` | `2026-08-12T00:55:55.864Z` | 前一 nightly 无新增 policy 文件 |
| `0.21.11` | `2026-08-13T05:23:44.256Z` | 旧 compaction engine 固定裁剪，无新增 policy；不同此前日报中的 Goal 状态变更 |
| `0.21.12-preview.1` | `2026-08-13T09:03:58.126Z` | 无新增 policy 文件 |
| `0.21.11-nightly.20260814.45c2e73080` | `2026-08-14T00:55:35.723Z` | 已包含，作为本窗证据与唯一候选版本 |
| `0.21.12-preview.3` | `2026-08-14T07:44:30.256Z` | 同一发布系列，但实际 engine 仍只有旧裁剪，无该策略 |
| `0.21.12-preview.4` | `2026-08-14T08:35:46.793Z` | 实现和 engine 具备同一行为，不拆家族重计 |

原始字段：[npm `time`](https://registry.npmjs.org/@qwen-code%2Fqwen-code)。逐 tag 读取 `packages/acp-bridge/src/journalGrowthPolicy.ts` 与必要 `compactionEngine.ts`，只收到 file 404 的 tag 不把整次 release 说成无效。未把同制品 [#9077 的遥测归属修复](https://github.com/QwenLM/qwen-code/pull/9077) 当成新恢复契约，也不扩扫不相关条目。Books 仅报告：Ch84 的平台恢复不变量不因一个 nightly 的最优默认值而改变；没有确定跨版本长期约束或独立生产测试。未执行制品或测试。

## 已写书稿的实际核验

- Ch28「Warmstart 是否节省训练，取决于迁移后的 Optimization Gap」：新增同形冻结 aligner 下独立深度层块、全局监督、重组与核算边界；自读保存的新段、两侧与 Review note。独立 `/root` 初核后要求去掉“独立重启实验”暗示，修为“各块可以独立排程”，独立实际写后再读通过。
- Ch33「Milestone 是中间 Credit 粒度，不是因果归因」：新增阶段到达人口/局部优势分母、训练仿真专有状态、单 policy 与未验证物理安全；自读保存的新段、两侧与 Review note。按独核明确旧离散段落指代及有分支/重复/回滚不套线性分母，实际写后再读通过。
- 不把两处独立写后通过当日级验收；未提交、推送或更改索引。

## 独立终审

- `/root` 复算新增 71 个唯一 arXiv v1 的官方日程下界与登记上界，检查原 GLM-5.3 条目及证据逐字不动、与前一原滚动窗 38 项 v1 无重复。逐批核准入、标准审阅和处置；只查受影响的漏项及跨日身份，无法归日的材料不补造日期。
- 独立终审发现并核了 Qwen Code 具名 release：与先前固定上限、同日不同分支制品对照，实际读取 exact tag 的增幅策略、回退裁剪测试与作者复核摘要；作者只证明制品静态行为，未实测恢复或线上效果。Qwen3.8-27B 按正式开放权重树另记。Kimi 0.36.1 的自动标题和 UI 变化、Gemini 页面确切落窗但缺新增系统机制、通用重复配方与科学应用不计入。
- 标准例：SMA 的同一 retrieval-set 结果分给其中多张 card，不是某单卡因果效应；默认推理预算的模型有单用户、无队列与便利性参数假设，不能推出生产费率。定点深入包括 OpScale、两处真实长期缺口、`12652` 的后续统计更正及 `12974` 对原早停/未见长度解释的实质反证。`12652` v2 传播 placebo 方差后正文 `p=0.0075→0.0745`，撤回的是名义阳性，不是论文；不重计事件或把无显著结果解释为无污染。
- 两个 Books owner 实际写后通过；未因其余文章触达 ROADMAP 或出现产品版本而新造书稿缺口。因日期、缺档或安全边界隔离的材料不支持正面结论、Books 或覆盖保证。机器校验只核结构和一致性。
