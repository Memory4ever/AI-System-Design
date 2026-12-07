# Daily Research — 2026-11-13

**规范：** V3
**窗口：** 2026-11-12 ～ 2026-11-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-13T09:36:15+08:00

## 1. 结论

今天值得保留的机制是：Agent 的恢复过程本身也可能启动工作，因此落盘时才拒绝重复 writer 已经太迟。

- Kimi Code 2.6.0 中的具体恢复修复把执行准入移到恢复 Loop 之前，并跨异步步骤持有 session lease。深入审阅仅限这个具名恢复/安全变化；两段论证已融入 Ch84，独立实际写后复核通过。
- arXiv 官方将美东 Nov11 列为假日，12个相关分类的当前公告头仍是 Nov11旧批次；日程与实际列表共同限定本窗没有常规公告批次。没有把前日列表搬成今天几百篇新论文，也不据此声称不存在机构提前公开正文。

本次到期来源为每日14项。已定位的本窗入口事件4项（Kimi两次发行、Meta两篇工程/供应链文章）归并为3个家族，贡献前排除2个，入选1个；必要证据与1项实际Books整合及写后复核已完成，独立日级验收通过，普通待办为0。导航条目、40条Qwen元数据和68条release变更不是当天论文数。外部覆盖限制在§5明确隔离，完成不表示这些来源缺口已恢复或全网无遗漏。原始依据见[当日检查记录](../_sources/daily-20261113/NOTES.md)。

## 2. 来源覆盖

以下均于2026-11-13检查，只处理Nov12窗口；每周来源没有扫描。结果限定于表列入口和停止范围。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research index](https://openai.com/research/index/)首屏从最新Nov06到Oct26，已早于窗口，未继续Load more旧页 | 已检查 | 不宣称未暴露渠道完整 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)实际Most recent最新Nov09，[Engineering](https://www.anthropic.com/engineering)最新Nov06；不把featured次序当时间序 | 已检查 | 无本窗命中；范围仅这些公开目录 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)首屏至October，定点核月级条目；Hydrogen精确官方日期字段换算属北京Nov13，非本窗；Carbon/Robotics/AlphaProof为Nov10、OmniFlash Nov05。[Research Blog](https://research.google/blog/)页1最新Nov11至Oct07；[Pubs](https://research.google/pubs/)只给年/venue | 受阻 | 公告/Blog已处理；Pubs日级新增切片无法确认，隔离而非零命中 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)正文零行；[Engineering](https://engineering.fb.com/)Intelligent Delivery官方带时区日期换算属北京Nov12，全文核心语义排除；[Newsroom AI](https://about.fb.com/news/tag/ai/)页1清洁制造亦为北京Nov12，明确范围排除，之后Nov06 | 受阻 | 两文章已关闭；替代入口不证明FAIR研究日级目录完整 |
| SRC-QWEN | [旧站](https://qwenlm.github.io/)迁移后，公开[文章接口](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)实际40条，全部核标题与两日期字段，均无Nov12；不按未排序数组首条停扫 | 已检查 | 当前接口集合已读完；未暴露total/next cursor，不作未暴露渠道或全站无遗漏保证；旧日期冲突不迁候选 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)/[updates](https://api-docs.deepseek.com/updates/)最新Oct17；[Harness releases首5条](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=5)最新rc.2为Nov11，后续至Oct28 | 已检查 | 无Nov12新事件，不重做前日rc.2审阅 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)26条最新2025-11；[kimi-code releases首5条](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=5)覆盖Nov12～10，Nov12正式/当日canary合一；68条变更按实际增量分流 | 已检查 | 本窗1家族；前日已公开权限/协议变化不冒新机制 |
| SRC-TENCENT-HUNYUAN | [Research全部列表](https://hunyuan.tencent.com/research)的既有浏览器平台Stop未解除；本次未重试受限会话或改道 | 受阻 | 本窗目录未取得，精确恢复条件见§5 |
| SRC-ZAI | 首查[Research](https://www.zhipuai.cn/zh/research)倒序页，Aug26至2025-12；[release notes](https://docs.z.ai/release-notes/new-released)最新Aug26；停止于旧页 | 已检查 | 无本窗命中，不据旧目录穷尽其他渠道 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research)及[论文页1](https://seed.bytedance.com/en/public_papers)1–20/247、13页，Newest→oldest最新Oct25；Blog无日期首项Seedream5.5进入原文核为Nov09，其余Aug及更早 | 已检查 | 未把页头无日期直接当零，不继续翻旧页 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)Latest Updates最新Nov11，后续Nov09/Nov05/May09/Apr30/Apr15 | 已检查 | 无本窗命中 |
| SRC-XIAOMI-MIMO | [主页](https://mimo.xiaomi.com/)8篇标日论文均旧；真实route manifest的16篇英文文章逐项查日期：6旧、1明确科学范围外、9无可用公开日/正文，路径见原始记录 | 受阻 | 9篇精确日期/正文保留项，不以copyright或route存在补日期 |
| SRC-MINIMAX | [英](https://www.minimax.io/blog)/[中](https://www.minimaxi.com/blog)当前整页最新H3Image分别Nov11/10，其后Oct22；[Agent Tech Blog](https://agent.minimax.io/docs/techblog)当前目录最新Nov05，其后Oct29/27 | 已检查 | 两语言日期差异均窗外，未搬旧候选 |
| SRC-ARXIV | [公告规则/2026假日](https://info.arxiv.org/help/availability.html)与[状态页](https://status.arxiv.org/)；CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA的`/new`日期头全部Nov11旧批次，CL/LG recent亦无Nov12段；具体URL形态及旧批次计数见原始记录 | 已检查 | 只证明本窗无常规公告批次，不证明所有早稿渠道无论文；不重筛旧批次 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [@moonshot-ai/kimi-code@2.6.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.6.0) | 2026-11-12 | 恢复时晚拒journal写入仍可能先启动通知turn → 在初始化/reset恢复前取得并跨异步持有既有session lease → 执行准入必须早于恢复副作用；2+2+2=6 | 深入完成 | 整合：`AGENT-PLATFORM`，[Ch84恢复论证](../../../../books/part-07-agent/84-agent-platform.md#长任务恢复依赖-event-log而不是-transcript)，实际写后复核通过 |

## 4. 证据与知识整合

### [@moonshot-ai/kimi-code@2.6.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.6.0)

本窗采用的是发行内[PR4848](https://github.com/MoonshotAI/kimi-code/pull/4848)的具体修复，固定commit `9ae2757d0385ca255ce3ca4bfd2babe6d31b0539`。PR在Nov11公开、Nov12合并，正式发行也是Nov12；没有把整个release当新论文。#4757前日有效审阅、#4663旧协议及#4822前日报审阅均复用而不重计。#4839的配置绑定和#4832的fork缓存问题已在Nov11公开，只作为发行兼容背景，不加本窗机制分。

旧路径的日志写guard拒绝过晚：初始化可以先恢复pending completion、创建可执行Loop并开始通知turn。实际代码而非过时的PR文字，在initialize/reset入口通过`runGate.acquire()`核当前资格并持有operation lease，跨异步恢复后finally释放，append guard继续防御持久写入。静态回归测试检查占用时无Loop/completion/LLM/turn.prompt、合资格重试只发一次相关通知，并检查idle计时不会提前释放operation lease。作者聚焦测试通过，完整并发suite仍非全绿；本项目没有运行测试或部署，不能由局部回归签跨进程崩溃、任意外部工具或exactly-once保证。吞吐/延迟不是本次命题，硬件、精度、长度、batch、并发、SLO不适用，未补造性能数字。

`AGENT-PLATFORM`的[Ch84](../../../../books/part-07-agent/84-agent-platform.md#长任务恢复依赖-event-log而不是-transcript)原有恢复对账、日志来源与提交顺序，尚未具体解释“恢复构造本身也能先启动工作”。两段新增论证已把该边界、lease的互斥/清理代价、原owner释放后的重试及失配处理融入原恢复主线，外部effect仍交[Ch78](../../../../books/part-07-agent/78-tool-calling.md#retryidempotency-与-exactly-once-幻觉)/[Ch81](../../../../books/part-07-agent/81-workflow.md#durable-execution-与-replay)对账。不是新增一套锁或把Journal安全泛化为任务安全；独立实际写后复核通过。

## 5. 缺口与下一步

普通可执行工作：无。必要证据、Books实际写入/写后检查、独立日级验收及校验已完成；不恢复前日Nov11的未完成队列。

本窗外部限制作为**终态保留项**隔离，不用于正面证据、不进入Books、不支持“无遗漏”或性能/安全保证：

- **Google Pubs日级切片**：当前目录只给年份/venue；已有Blog与公告不能证明全部Nov12论文。需要官方日期化列表/导出或精确文章的可核公开日，恢复只核对应Nov12来源片，不审全年目录。
- **Meta Research动态研究目录**：当前原始入口没有可读正文；Engineering/Newsroom只是已处理替代入口。待合法可读的官方研究目录/导出恢复本窗，不能用新闻搜索未命中签零。
- **Hunyuan全部列表**：既有浏览器平台Stop未解除。只有原平台限制解除或合法继续条件明确后重开；不换浏览器、代理或API绕行。
- **MiMo9条无可用公开日/正文**：[原始记录的精确route清单](../_sources/daily-20261113/NOTES.md#精确外部保留项)。缺少当窗归属所必需的官方发布日期/正文，不列确定候选、不打零分；取得对应原件后逐项恢复，不重扫已证旧日6条。范围外material-research不在恢复队列。

窗外恢复线索：[Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)页面仅日签Nov12，但官方JSON-LD/`name=published_time`为`2026-11-12T18:00:00+00:00`，属于北京Nov13，应在Nov14 Daily处理。独立核验后已纠正本次新草稿的日期初判，不计今天候选/评分/Books；已读原文与模型卡证据留[当日原始记录](../_sources/daily-20261113/NOTES.md#gemini-4-hydrogen窗外供nov14恢复)以便定点复用。没有更动任何既有日报候选日期，也未创建明日报告。今天是周五，不生成Weekly；年度补查保持暂停。

## 6. 复核

复核者：`nov13_reader`（非报告及Books作者）

结论：通过

已完成准入校准、Kimi必要源与实际Books写后核验（R4）、日级语义验收（R8）；纠正旧变化重复计入、锁释放表述以及仅凭页面日签导致的两项日期初判。Meta Intelligent Delivery恢复为本窗后，按其实际广告utility/漏斗联控增量和仍待建设的LLM/GPU控制边界作贡献前排除，不只靠领域标签；Hydrogen改留真实北京日恢复线索。复核覆盖唯一拟入选及其实际写入；排除按来源/主题/理由分层抽检，独核4/12 arXiv日期头、Qwen40条双日期、Meta两原文及Seed首项，不称所有排除项二次全量验证。详见[独立记录](../_sources/daily-20261113/REVIEW.md)。

`validate_research.py --report`的1份V3检查通过；8处本地链接及锚点无缺、标题/表格/围栏检查通过。Ch84限定`git diff --check`及本日新文件空白检查无错误；实际改动仅本日报/原始记录/复核与Ch84两段和来源注，保留运行前27284项staged文件，不stage、commit、push。结构校验不替代语义验收；终存状态读回在同一独立记录中维护。
