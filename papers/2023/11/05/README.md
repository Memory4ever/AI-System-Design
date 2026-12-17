# Daily Research — 2023-11-05

**规范：** V3
**窗口：** 2023-11-04 ～ 2023-11-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-11T11:04:00+08:00

## 1. 结论

本窗有两项可定位的工程证据。ChatGLM3 将原生工具调用映射到当时的 OpenAI 风格接口，但非流式和流式发出调用结果的条件不同，不能把兼容字段当作兼容行为。DeepSeek-Coder 的公开复核则区分了两件事：用作者已生成的答案复评分，与固定条件从模型重新生成答案。前者成立不证明后者成立。

两家族的局部实现、证据与 Books 决定见 §4；现有书章已讲清工具提案与执行隔离、监督目标与评估对象，未写 Books。周末 arXiv 常规频道未出现本窗新公告；旧档与个别日期不清的制品不作为零命中或完整覆盖的依据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 完整解析 1,457 个带日期节点，转北京时间筛窗为零；最近技术发布为 11-06 DevDay | 已检查 | 仅此公告来源切片，不外推非 RSS 渠道 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与[官方新闻](https://www.anthropic.com/news?subjects=alignment)；定点核 11-01 峰会与 11-05 [政策综述](https://www.anthropic.com/news/policy-recap-q4-2023)，后者不提供新研究机制 | 受阻 | 历史 Research 的 exact CDX 空；不将政策转述入选，也不称 Research 零命中 |
| SRC-GOOGLE-AI | [Google Research 11 月博客档](https://research.google/blog/2023/11/) 一页读到 11-01，日期 11-03 和 11-07 之间无本窗条目；[DeepMind 论文目录](https://deepmind.google/research/publications/)与机构域主题补检 | 受阻 | 两个 Publications exact CDX 空，只能闭合博客切片，缺可查同期目录正文 |
| SRC-META-AI | [当窗 11-03 18:22Z Research 首页](https://web.archive.org/web/20231103182212id_/https://ai.meta.com/research/)实际回放；检查模型、训练与视觉发布入口，展示 LLaMA 等既刊内容；另查现行 Research 及日期词 | 受阻 | 同期首页是精选快照，缺同期 Research 成果查询页的完整当窗页尾 |
| SRC-QWEN | [Qwen 近窗主干](https://github.com/QwenLM/Qwen/commits/main/?since=2023-11-03&until=2023-11-05)无返回 commit group；[当前 Blog](https://qwenlm.github.io/blog/)与[阿里官方 Qwen 2.0](https://www.alibabagroup.com/zh-HK/document-1656794610027986944)核到此次新品是 10-31 | 受阻 | 不把当前迁移目录和单仓空切片当 2023 官方发布全集 |
| SRC-DEEPSEEK | [DeepSeek 官网](https://www.deepseek.com/)、[Coder 主干近窗](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-11-03&until=2023-11-05)五条窗内 Git 记录、空的 Releases 入口及 [HumanEval 复核结帖](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1793036761)；同一家族 | 受阻 | 结帖公开时间已定，独立 Instruct 评测脚本的确切当窗可见性另隔离，见 §5 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)止于 2024-05-29；[官方 GitHub](https://github.com/MoonshotAI)现行入口与当窗长文本/模型主题补检 | 受阻 | 缺 2023 已公开的长上下文技术公告和历史目录，不将现档下限当未发布 |
| SRC-TENCENT-HUNYUAN | 按用户授权继续暂停 | 受阻 | 仅在用户授权后恢复，不称无命中 |
| SRC-ZAI | [智谱 Research](https://www.zhipuai.cn/zh/research)及[ChatGLM3 主干](https://github.com/zai-org/ChatGLM3/commits/main/?since=2023-11-03&until=2023-11-05)，窗口内 6 个主干提交，含 4 次可具名核对的 PR 合并 | 受阻 | 本仓具名变更已处理；缺官方 Research 同期可查询论文档 |
| SRC-BYTEDANCE-SEED | [2023 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 `x-tt-locale: US` 实取 11/12，末页无后续 token；北京时间日期字段没有 11-04，相邻为 10-20 和 11-18 | 受阻 | 缺第 12 条身份及其历史正文；可见日期也不独立证明当时已公开 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[ERNIE 主干切片](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-11-03&until=2023-11-05)无 commit group；[百度 ERNIE 4.0 原公告](https://developer.baidu.com/article/detail.html?id=2143694)属 10-17 | 受阻 | 当前站未提供本窗技术博客正文、日级目录或页尾 |
| SRC-XIAOMI-MIMO | [官方 MiMo 技术报告与发布仓](https://github.com/XiaomiMiMo/MiMo)的 MiMo 系列首批公开记录属于 2025 | 不适用 | 不外推到 2023 的其他小米研究 |
| SRC-MINIMAX | [英文 Research](https://www.minimax.io/blog)可见首屏技术文章尾至 2025-10，[中文 Blog](https://www.minimaxi.com/blog)到现行资讯页；定点检索 2023 本窗长上下文/多模态技术 | 受阻 | 缺当窗官方技术原件或同期中文归档；不从当前页尾推零 |
| SRC-ARXIV | [含 2023 的官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L17-L40)及[窗内起点附近](https://web.archive.org/web/20231103162227id_/https://arxiv.org/list/cs/new)、[窗尾附近](https://web.archive.org/web/20231104155343id_/https://arxiv.org/list/cs/new)同为 11-03 旧榜，邻接抓取与联合时钟一致；[主题和日期补检](../_sources/daily-20231105/DISCOVERY.md#arxiv-公告与主题查漏) | 已检查 | 常规 CS 公告窗口；没把旧榜 605 条当成本窗命中或检查绝对全集 |
| 表外：[xAI](https://x.ai/news/grok) | [北京时间 11-04 预告](https://x.com/elonmusk/status/1720660977786433810)不披露可核验机制；[明确发布帖](https://x.com/elonmusk/status/1721027243571380324)和存档欢迎页已在北京 11-05 | 受阻 | 现技术页的迁移标签与同期首页边界不同，暂不宣称技术正文历史首发日，见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [ChatGLM3：兼容 openai function call 接口（PR #151）](https://github.com/zai-org/ChatGLM3/pull/151) | 2023-11-04 | 上游合并变更：将原生工具消息转换为旧式结构化 API，并暴露两种调用返回语义的边界；2 + 2 + 1 = 5 | 深入完成 | 仅报告：具体示例的兼容变化；稳定的解析/验证/许可区分在 Ch78 已有 |
| [DeepSeek-Coder：Reproducing HumanEval scores，复核结帖](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1793036761) | 2023-11-04 | 以 33B Base 具名复核区分结果复评分和等价条件重新生成；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [完整评估对象](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) |

## 4. 证据与知识整合

### [ChatGLM3：兼容 openai function call 接口（PR #151）](https://github.com/zai-org/ChatGLM3/pull/151)

11-03 公开提案不是本窗首发。本窗是 `2023-11-04T07:34:47Z` 合入上游 `dev`，并非默认分支或打包版本发布。读[实际差分](https://patch-diff.githubusercontent.com/raw/zai-org/ChatGLM3/pull/151.diff)与[固定合并](https://github.com/zai-org/ChatGLM3/commit/24b1bc08aac6bd6035cbaf7420235c6ec161d998)：`openai_api.py` 改用 `functions`、`function_call` 等旧式字段；`utils.py` 将外部函数结果映回模型的 observation。非流式以解析到的结构化结果决定结束原因；流式又借生成终止信号发出 `function_call`，若解析失败，不能假定该原因一定带可用对象。原 `stop`、`stop_token_ids` 和 `return_function_call` 不再接受原语义，默认采样也变了。只证明确版适配，不等于任意 SDK、SSE 客户端或现代工具协议兼容。

同家族 [#140](https://github.com/zai-org/ChatGLM3/pull/140)只修双语模板的展示换行与图片占位，不能说改了 tokenizer。[#131](https://github.com/zai-org/ChatGLM3/pull/131)除了给演示客户端加 SFT 模型与 P-Tuning prefix 制品的装载选择，还在训练样例中区分 assistant 调用及环境 observation：后者仍在条件历史中，但不作为训练目标；`MultiTurnDataset` 按下一 token 标签对齐。这里是已有监督机制的具体实现，不是新学习算法、权重首发或质量实验。[Ch29 的 loss mask 小例](../../../../books/part-04-training-system/29-sft.md#一个-loss-mask-小例子)已区分可见上下文与被监督目标；[Ch78 的 Proposal 流程](../../../../books/part-07-agent/78-tool-calling.md#模型输出只是-proposal)已分开解析、语义验证和执行授权。未运行旧 SDK 或模型，也不宣称代码提供工具执行授权；本次不改书。

### [DeepSeek-Coder：Reproducing HumanEval scores，复核结帖](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5#issuecomment-1793036761)

GitHub 结帖原字段 `createdAt=2023-11-03T20:12:25Z`，北京 11-04。开帖和相关模型之前已公开可用；本窗不是权重或榜单首发。[原讨论](https://github.com/deepseek-ai/DeepSeek-Coder/issues/5)区分了作者所报 33B Base HumanEval、不同生成设置的外部重跑，以及获取作者输出后重算。复核者说明取得作者给出的生成结果后，可复现所报评分，并指出不同重跑的 dtype、长度上限以及后处理不齐。它支持把 scorer 复评分从生成复现拆开；不证明哪个单一参数导致分差，也不证明基准新排名或完全复现。用户材料缺少固定生成文件、精确权重 revision 和完整环境硬件；没有运行外部生成程序。

同日 Git 时钟的 [Instruct 评测脚本](https://github.com/deepseek-ai/DeepSeek-Coder/commit/118e71a1af613b00bba0ac5aa9c31f733ae58aed)不是这次 33B Base 重跑。代码只说明当份实现如何包装提示、取生成片段后评分，不能替代可比实验或把两条记录连成「修复原分数」。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)已经要求版本、模板、解码和 evaluator 随评估对象冻结；不为这次有限复核改书。

## 5. 缺口与下一步

- **终态保留项，DeepSeek 脚本：** 需要带 `118e71a1...` 的同期公开 PushEvent/原始主干快照，或可限定窗内可见性的发行原件。当前只有 Git 时钟、后来的同路径引用与未含头 SHA 的事件索引，不能用于当窗制品公开、评测得分或 Books；仅对该制品定点重开。
- **终态保留项，Grok 技术页：** [旧首页 11-03 20:25Z](https://web.archive.org/web/20231103202501id_/https://x.ai/)为 xAI 开站内容，[旧首页 11-05 05:15Z](https://web.archive.org/web/20231105051542id_/https://x.ai/)已有技术正文，两捕获之间跨窗。取得当窗同正文的官方公告/原始缓存，才定点重开技术页归属；不改变已确认的窗内预告排除和北京 11-05 的具名发布帖。
- **终态保留项，机构目录：** Anthropic、Google Publications、Meta Research、Qwen、Moonshot、智谱 Research、百度、MiniMax 按 §2 的同期可翻页目录或可验证日期的具名发布定点重开；Seed 只有缺失的第 12 条和不能恢复的历史载荷。全部保留项均不用于正面证据、Books 或无遗漏判断。混元只在用户另行恢复后推进。

## 6. 复核

复核者：主会话（非本报告作者）

结论：通过

复读两家族全部拟入项原件，核准 #151 的合并时间和分支、流式解析失败的具体边界及 33B Base 结帖的 UTC 时钟和评论原文；明确分开复评分与未完成的可比重生成。逐个复查同家族 #131、#140、#153 差分及训练制品、展示纠错、转引测试的不同处置，补正 #131 的目标对齐；对读 Ch29、Ch66、Ch78，未改 Books。来源抽核取 arXiv 1 个完整窗尾回放并核 DST 与具名 Lafite-RL DOI、xAI 两份首页及当日预告、Seed 带地区头的真实停止位置；其余机构历史目录只验收已申明的取证范围与恢复点，不声称全档重读。

机器检查：`python3 -B scripts/validate_research.py --report papers/2023/11/05/README.md` 通过；格式校验不替代上述原件复核。
