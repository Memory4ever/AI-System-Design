# 2025-01-19 Daily：来源与筛选记录

窗口为北京时间 `2025-01-18` 整日（UTC `[2025-01-17 16:00, 2025-01-18 16:00)`）。本日从原始来源独立恢复，不使用 Weekly 候选或判断。检查开始：`2026-12-02T11:25:00+08:00`。

## READY / PRE：首批准入校准请求

送审时确认候选 **0**；以下是本窗边缘/代表性排除，不作拟入选、评分或 Books 判断。机构来源尚有检查在推进，当前判断不是最终零候选结论；有新拟入选项先补送准入。

| 家族 / 入口 | 原始依据与实际判断 | PRE 请求 |
| --- | --- | --- |
| MAPS `2501.10768v1` | 检索索引显示 Jan 18；[官方 v1](https://arxiv.org/abs/2501.10768v1) 实为 `Sat, 18 Jan 2025 13:54:00 UTC` 提交；[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.10768) `arxiv.content` / `findable`，`registered=2025-01-22T04:41:49.000Z`。按当年 arXiv 普通周末提交节奏最早亦在本窗之后。完整题摘实际是电路图理解、物理模拟与收集的电路题验证，不能把这一结果外推为通用多模态机制证据；ROADMAP 暂缓的 AI for Science。v2 是 7 月提交，非本窗事件。 | 检验是否混同提交与公开、是否把领域结果错当通用机制。 |
| MiniMax-01 | [英文官方公告](https://www.minimax.io/news/minimax-01-series-2)和[中文目录](https://www.minimaxi.com/blog)均为 2025-01-15。官方项目核心说明公开了 Lightning Attention + Softmax + MoE 的混合架构及长上下文训练/推理设计；主线相关，不因窗外而否认贡献，但 15 日的发布不能重复登记为 18 日事件。 | 检验是否以发现、收藏或邻日前沿替代原发布。 |
| Kimi k1.5 | [作者 GitHub 仓库](https://api.github.com/repos/MoonshotAI/Kimi-k1.5) `created_at=2025-01-19T15:42:57Z`；[首个含报告 PDF 和 README 的可见提交](https://api.github.com/repos/MoonshotAI/Kimi-k1.5/commits/b6c2b5220d64521ef59292b0d56fb0ddb8078bb9) `2025-01-20T12:23:01Z`。仓库创建不等于报告公开，而且两者都在本窗外；不据此断言所有渠道的全球首公开。 | 检验是否混同建仓、文件可见和公开日。 |

### arXiv 窗口初证（供准入复核）

- [2025-01-06 官方公告规则原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：通常美东周日到周四 `20:00` 公告，周五、周六不公告；审核会延迟，节假日/临时也可推迟；公告前不分配最终 arXiv ID；2025 假日表包含 1 月 20 日。美东 1 月为 EST；上一常规批次美东 1 月 16 日周四 `20:00` → 北京 1 月 17 日 `09:00`；下一常规批次美东 1 月 19 日周日 `20:00` → 北京 1 月 20 日 `09:00`。北京时间 18 日实际从美东 17 日周五 `11:00` 至 18 日周六 `11:00`，两个部分均不含常规批次。
- [DataCite API](https://api.datacite.org/dois) `client-id=arxiv.content`、`query=registered:[起始 TO 结束]`、`page[size]=1`，按 UTC 两段：`2025-01-17T16:00:00Z..23:59:59.999Z`、`2025-01-18T00:00:00Z..15:59:59.999Z` 均 `total=0,totalPages=0`。控制：17 日 `00:00..15:59:59.999Z` 737 条（样本 `2501.09208`）、20 日 UTC 整日 603 条（样本 `2501.10088`），两样本均为 `findable`；18 日 `16:00Z` 至 19 日 `23:59:59.999Z` 亦为 0。按 [DataCite 字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)，登记查询用于辅助发现和日期组合上界，不把窗内零登记解释成 arXiv 或其他发布渠道都无任何公开事件。
- [arXiv OAI-PMH](https://export.arxiv.org/oai2?verb=ListIdentifiers&metadataPrefix=arXiv&set=cs&from=2025-01-18&until=2025-01-18) 返回 `noRecordsMatch`；它是当前元数据集的 UTC datestamp 补线，不是历史日公告。`export.arxiv.org/api/query` 的两端时间+12 分类主题提交检索返回 403；不用失败的请求支持零结果。`web.archive.org/cdx/search/cdx` 查询 `arxiv.org/list/cs.CL/new`，`from=20250117&to=20250120&filter=statuscode:200&output=json&limit=15` 返回 `[]`，不推断官方历史公告。官方 2025-01 月表能打开（`cs.CL` 月页显示 1361 entries，首 50 条），它不是按公开日过滤的日清单，因此不展开整月逐项审查。
- [Hugging Face 当日推荐 API](https://huggingface.co/api/daily_papers?date=2025-01-18) 返回 `[]`；窗口词补检能找到 `2501.10768`，但其 Jan 18 索引日期先回到上表 v1 核实，不作发布依据。

独立 PRE 校准：`/root` 核对三项代表排除与当年日程，独立复算窗前后对照和两段窗内 `registered` 值；同意排除，且不得把辅助查询零结果外推为排除例外公告。后续未发现需要加送的拟入选家族。

## 机构入口与停止位置

按每日清单顺序记录。辅助网页搜索收窄于 `2025-01-17..19` 相邻日期和各站主线主题；日期级官方公告按页面公开日，原件有确切时区时间则归档到北京时间。企业目录较晚或只返回宽列表时，离开当前索引不等于历史零结果。

| 来源 | 原件、查询与停止位置 | 判断 |
| --- | --- | --- |
| `SRC-OPENAI` | [Research](https://openai.com/research/) 与 [Newsroom Research](https://openai.com/news/research/)；列表前屏是 2026-11，`?page=10/20/30/40` 可读部分仍为相同日期，归档通过 Load more 而非该参数。[ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) 目标片段有 1 月 14、17 日；17 日是自定义指令的 UI 和 rollout，照顾现有设置，未披露模型、Agent 机制或新的可靠性证据。[API Changelog](https://developers.openai.com/api/docs/changelog) 一月段最近为 21 日 o1 扩大访问和 31 日 o3-mini；[Operator](https://openai.com/index/introducing-operator/) 是 23 日。站点筛查边界为 Jan 17–19 邻近日与 model/research/agent/evaluation。 | 有日期的记录未见窗内候选；旧 Research 出版列表无当日可复核切片，不用当前首屏替代。 |
| `SRC-ANTHROPIC` | [Research](https://www.anthropic.com/research) 当前列表，`?page=12` 仍显示 2026 最近内容；[Alignment Science Blog](https://alignment.anthropic.com/) 到 January 2025 段唯一笔记；[笔记原件](https://alignment.anthropic.com/2025/reward-hacking-ooc/index.html) `.section-authors` 有 `data-published="January 21, 2025"`。[Alignment faking](https://www.anthropic.com/research/alignment-faking) 是 2024-12-18。站点定点补查 model/Agent/reliability，无另一窗内原件。 | 一月笔记窗外；安全意义仅为训练数据来源和模型行为应独立验证。未恢复 Research 其他栏目完整日档，保留覆盖限制。 |
| `SRC-GOOGLE-AI` | [DeepMind Research Publications 第 3 页](https://deepmind.google/research/publications/page/3/) 页内目录日期跨过 17 日、22 日且无 18 日目录项；[Google Research 一月 Blog 归档](https://research.google/blog/2025/01/) 覆盖 16、22、23 日；[Google Research Publications](https://research.google/pubs/?year=2025) 检查年级筛选入口，仅有 year/team/research-area，不能恢复 18 日全切片。没有查询、重试或代查被排除家族，无论目录偶遇与否均不采用。 | 允许部分未见窗内原件；Google Research 日级发布档及授权排除单列，不宣称 Google 全覆盖。 |
| `SRC-META-AI` | [Meta Research](https://ai.meta.com/research/) 现页与 [AI at Meta Blog 第 12 页](https://ai.meta.com/blog/?page=12)，日期段最邻近为 16 日 Segment Anything 2 使用案例、22 日 Codeium 工程案例；同页 Jan 日期序列为 8/9/14/16/22/23/30。站点定点补查 FAIR model/research。 | 日期夹持中未见 18 日原始发布；案例不当作架构变更，不对 Meta 全站作断言。 |
| `SRC-QWEN` | [Qwen Blog 第 4 页](https://qwenlm.github.io/blog/page/4/) 日期从 1 月 14 日 [PRM](https://qwenlm.github.io/blog/qwen2.5-math-prm/) 跳到 1 月 21 日 [Global-batch load balance](https://qwenlm.github.io/blog/global-load-balance/)，两者有 `+0800` 目录字段；[Qwen2.5-1M](https://qwenlm.github.io/blog/qwen2.5-1m/) 是 27 日。GitHub 仓库搜索 `org:QwenLM created:2025-01-16..2025-01-20` 第 1 页无命中（`incomplete_results=false`），只证建仓索引。 | 已跨过目标日期，无窗内原始发布命中。 |
| `SRC-DEEPSEEK` | [DeepSeek](https://www.deepseek.com/) 与 [官方 Change Log](https://api-docs.deepseek.com/updates/) 目标片段跨 2024-12-26 V3 至 2025-01-20 [R1 release](https://api-docs.deepseek.com/news/news250120)；[V3 Releases](https://github.com/deepseek-ai/DeepSeek-V3/releases) 和主线公开 commits 的本窗 UTC 子段无合格事件。 | 已跨窗，R1 不挪入本日。 |
| `SRC-MOONSHOT` | [Kimi Platform Blog](https://platform.kimi.com/blog) 可见日期跨 `2024-09-02` 到 `2025-02-17`；[Kimi 研究博客](https://www.kimi.com/blog/) 显示 k1.5 `2025-01-20`。GitHub `org:MoonshotAI created:2025-01-15..2025-01-21` 第 1 页仅 `Kimi-k1.5`，服务标为完整；本库 commit 列表尾端为 PRE 的首个含报告版本。[arXiv v1](https://arxiv.org/abs/2501.12599v1) 为 22 日提交。 | 平台与核心报告无窗内事件；以官方日期 20 日为窗外线索，组织建仓日期不计发布。 |
| `SRC-TENCENT-HUNYUAN` | 本次授权明确排除整源。未查询、未重试、未以任何替代入口恢复。 | 授权保留项，不是零命中。 |
| `SRC-ZAI` | 首查[智谱 Research](https://www.zhipuai.cn/zh/research)（动态目录），检查[官方发布说明](https://docs.z.ai/release-notes/new-released) 一代档目前能见到 2025 年 9 月以后的日期，未给本窗端点。[GLM-4](https://github.com/zai-org/GLM-4/) 的 releases/commits 无窗内事件；组织搜索 `org:zai-org`、`org:THUDM` 分别加 `created:2025-01-16..2025-01-20` 完整第 1 页各 1 条，详见下节。 | 近窗公开项目能处置；无法恢复官方论文档的 Jan 18 子集。 |
| `SRC-BYTEDANCE-SEED` | [Seed Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)及[Frontier Research](https://seed.bytedance.com/en/blog_list/frontier-research)。论文日级窗不能从默认 SSR 抽出：`loaderData["(locale$)/public_papers/page"]` 为 19 条、`total=299, has_more=true`，`?year=2025` 同样 19 条且可见日期仍为 2026 年 9–11 月。`org:ByteDance-Seed created:2025-01-16..2025-01-20` 第 1 页 0，`incomplete_results=false`；[Seed Edge 官方文](https://seed.bytedance.com/en/blog/embarking-on-the-unknown-frontiers-of-ai-bytedance-launches-seed-edge-research-program) 日期为 `2025-01-23`。 | 项目与有日期博客未见窗内原件；列表分页/年过滤不能覆盖本日，停止在两组 SSR 首批，不遍历全年。 |
| `SRC-BAIDU-ERNIE` | 从[技术博客](https://ernie.baidu.com/blog/zh/)到[现行研究目录](https://ernie.baidu.com/zh/research/)；前者现页最早 `2026-04-15`、后者最早 `2025-06-30`。同期 [PaddlePaddle/ERNIE Releases](https://github.com/PaddlePaddle/ERNIE/releases) 所见最早 2025-06-30，本窗主线 commit 检索为空。站点文心/ERNIE 加日期补查未定位窗内旧档。 | 现行入口没有历史窗口，应补原技术存档；不称 1 月文心项目不存在。 |
| `SRC-XIAOMI-MIMO` | [MiMo 项目站](https://mimo.xiaomi.com/) 与 [XiaomiMiMo GitHub 组织元数据](https://api.github.com/orgs/XiaomiMiMo) `2025-04-19T14:30:16Z`、[MiMo 模型仓库](https://api.github.com/repos/XiaomiMiMo/MiMo) `2025-04-26T09:31:17Z`；可见公开起步 2025 年春季，未发现当窗已存在的 MiMo 来源。 | 此来源在历史窗口不适用；不推断内部研发起点。 |
| `SRC-MINIMAX` | [英文 Blog](https://www.minimax.io/blog)、[中文技术博客](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)。中文归档从 Jan 15 MiniMax-01 至下一批已是 2025-10；英文 [MiniMax-01 官方公告](https://www.minimax.io/news/minimax-01-series-2) 亦是 Jan 15；[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 的当前入口呈现 MiniMax Code Research，未提供 Jan 2025 归档。组织 `org:MiniMax-AI created:2025-01-16..2025-01-20` 完整首批无仓库；MiniMax-01 本窗 releases、主线 commits 无命中。 | 已查工程/研究主线近窗公告及公开项目，无窗内事件；不声称当前 Agent 专栏补齐历史。 |

GitHub releases 用 `per_page=30` 或 `50` 读取可见页，再筛 `published_at`；commits 用 `since=2025-01-17T16:00:00Z&until=2025-01-18T16:00:00Z`，如有命中才核验事件版本与开区间上界，不把 commit 时间解释成发布日。

## 补发现和代表性排除

- `ComplexFuncBench` 家族（Z.ai）：[首个正文/评测文件提交](https://github.com/zai-org/ComplexFuncBench/commit/2c843e4dbfdad43edfb26227ec67524eb6a29e74) 为 `2025-01-17T03:02:15Z`，[下一评测修改](https://github.com/zai-org/ComplexFuncBench/commit/f9d2db8785ecb55860051e6ce59d9d130053876c) `03:14:10Z`；此后最早 README 提交为 20 日 UTC，未见 18 日的版本或 tag。[arXiv v1](https://arxiv.org/abs/2501.10132v1) `2025-01-17T11:41:53Z` 提交，[DataCite](https://api.datacite.org/dois/10.48550/arxiv.2501.10132) `arxiv.content/findable`，`registered=2025-01-20T02:34:40.000Z`，常规最早 `2025-01-20T01:00:00Z`，BJT 同日。是函数调用持续约束与上下文评测的相关工作，但这个 arXiv 公告区间与 GitHub 可见时间都不落窗；不把未公证的建仓与可访问性写成首次公开日。
- `THUDM/T1` 是清华/智谱谱系的 RL Scaling and Test-Time Scaling 项目（有自己的命名空间，不属于被排除来源）。[作者发布记录](https://github.com/THUDM/T1) 宣布 2025-01-22 提供论文和 SFT 数据；[提交记录](https://github.com/THUDM/T1/commits/main/) 首条为 16 日，下一条 20 日 UTC 修改 README，22 日加论文链接。非本日发布。
- `CodeSmellEval` `2412.18989`：作者履历将 1 月 18 日和 arXiv ID 并列；[官方记录](https://arxiv.org/abs/2412.18989) 的 v1 `2024-12-25T21:56:35Z`，v2 为 `2025-01-18T20:14:21Z` 提交，后者为北京时间 19 日，已晚于本窗。完整题摘讨论代码可维护性评价而非仅正确率，项目相关但不是本窗修订。不因这一例子推断 v2 内容重要性或真实公开日。
- [arXiv 官方月表](https://arxiv.org/list/cs.CL/2025-01) 替换分类名核对全部 12 个入口：`cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`。默认页首批 50（小类 OS 共 22，PF 共 48），月页不按当日公告排序/切片，因此只确认入口位置，默认停页，不把 12 类当全月待审队列。本窗主题补检范围为架构/上下文与训练后训练、语言/多模态生成、世界模型/VLA、GPU/编译/分布式/缓存、Agent/RAG/检索；见上方 arXiv 窗口初证，注册正对照的 `2501.09208v1` 提交 `2025-01-15T23:54:05Z`、登记 `2025-01-17T02:35:23Z`；`2501.10088v1` 提交 `2025-01-17T10:15:03Z`、登记 `2025-01-20T02:33:31Z`；与两侧常规公告日一致。两对照仅证查询工作，不列为主题候选；窗内没有明确的迟登记先公开、提前/延期公告或重要修订原件。
- 会议与基础设施按需未触发：[ICLR 2025 Dates](https://iclr.cc/Conferences/ICLR2025/Dates) 正式决定为 `Jan 22 '25 (Anywhere on Earth)`（页面用 `2025/01/23 11:59:59 UTC` 倒计时）；本窗原始候选未指向其他会议批次，已查入口也没有触发重要评测轮次、协议或系统版本。未扫描 Weekly 来源，也没有建立 OpenReview 投稿扫描或打开被排除家族。日期示例不构成会议来源的全面日历证明。

最终当窗确认候选 0，标准/深入审阅 0，未改 Books。此数字只覆盖上列许可范围及可核验的日级公开事件；外部和授权缺口见报告 §5。
