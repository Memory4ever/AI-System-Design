# 2026-07-19 Daily 遗漏补查：来源与筛选停点

作者：`jul19_supp_author_nov14`；唯一非作者：root。执行时段：2026-11-14 05:54～06:04 +08:00（后续续写另记）。只 own 本日 Report/_sources，未读其他日报技术材料，未写 Books/State/索引。

## 边界与原件

- [BASELINE_20261114.md](./BASELINE_20261114.md) 为开始修改 Report 前的真实磁盘副本；原候选为空；原小时窗与整个原 §4 连续块保留。补充窗口仅 2026-07-18 完整 BJT 自然日，旧项只去重。
- 依次重读本日适用 AGENTS、研究合同、来源清单每日组及 arXiv 主题、Report 合同、Prompt、ROADMAP、本日 State 路由。旧 DOI `created` 空桶与旧机构源“不适用”不是本次证据。
- `SUP_RAW_<名称>_20261114.json` 保存 URL、实际请求时间、HTTP 状态、最终 URL 与完整原始响应；HTTP 200、壳与原件数量均不表示覆盖完成。工具 `supp_fetch_20261114.py` 只取原件，未自动作准入判断。
- 使用 using-agent-skills 的范围与证据检查。写作样本查 `Daily Research` 无合适结果，遵循仓库六部分合同，不声称匹配了检索风格。

## 每日源实际范围与停止位置

| 来源 | 本日真实检查与停止位置 | 结果与限制 |
| --- | --- | --- |
| SRC-OPENAI | Research/News 原入口；完整官方 RSS（`OPENAI_RSS`）按 BJT 目标日检查，邻项 7/17 scorecard 与 7/20 safety-alignment，目标日无 RSS item | RSS 暴露片检查完，不外推所有独立子站；搜索误中的 incident 页与 status 页见下面样本 |
| SRC-ANTHROPIC | 主 Research 首页只到9月，`?page=4` 与主页相同 SHA，不能冒充翻页；继而读页面实际链接的 Alignment/Engineering/Frontier Red Team/Interpretability/Societal Impacts/Economics/Science 七团队目录的日期导航，均已到目标日前；例如 Alignment 8/28→7/8，Red Team 7/24→7/9，Social 8/26→7/13，Economics 8/12→7/14，Engineering 10/13→5/25 | 暴露目录目标日片无条目；Science 仅日期导航，不纳入暂缓领域研究；没有逐项审阅所有团队材料或其附件 |
| SRC-GOOGLE-AI | DeepMind Research→Publications 第1页日期 7/28→7/15 跨窗；DeepMind RSS 100项覆盖至2025-12，原RSS字段目标附近7/17→7/21；Research RSS 100项覆盖至2025-12，原RSS字段目标附近7/15→7/22（分别18:06Z与21:32Z，换算BJT为7/16与7/23，均排除7/18）；Google Research Pubs 原入口/`?year=2026` 暴露的是年度/当前结果，且该参数未实际选中年份；读取页面实际公开过滤JS后，只见year/area/team和search，没有按日历史公开索引 | 两 Blog RSS 与 DeepMind 暴露目录目标日片无条目；Google Research独立论文目录7/18历史片未恢复，隔离为外部保留。不把779页全部结果转队列或冒充2026年465条已审 |
| SRC-META-AI | Research 返回当前动态壳；实际 Blog 原件（`META_BLOG`）日期导航 7/21→7/9，7/27与7/7等邻项；`/research/publications/`原件仅“Sorry, this content isn't available right now”；日期定向补检无命中 | Blog 暴露片无目标日条目；Research 独立论文目录的历史目标日片不能由壳或搜索零结果证明，隔离为外部保留 |
| SRC-QWEN | 原github.io站明确迁移；新站 JS 公开路由还原到官方 GET `/api/v2/article/retrieval?type=qwen_ai&language=en-US`（40篇）；另取实际页面使用的 `/api/page_config?code=research.research-list`（60条，最晚2025-12）及 latest-advancements（19条，最晚2025-09） | 仅日期导航；40篇逐项检查原内容 `datePublished`，而非extra索引date。Image3.0 原内容7/16 10:00+08，extra7/21不作为首公开；AgentWorld原内容6/22，extra6/23；FlashNext原内容8/3而extra8/26。没有7/18原文日期，未把宽返回变题摘队列 |
| SRC-DEEPSEEK | 官网研究入口和官方 Change Log（`DEEPSEEK_CHANGELOG`）真实日期标题7/31→4/24跨窗；`/news`落首页不是News列表 | 官方暴露更新目录目标日片无条目，不拿news空路由作零 |
| SRC-MOONSHOT | 登记旧Platform Blog停2025；跟随Moonshot现官网Research链接到实际`www.kimi.com/blog/`，目录10/24→7/16 K3及PerceptionBench→4/20 | 实际新研究目录目标日片无条目；没有重读7/16候选或转移其归属 |
| SRC-TENCENT-HUNYUAN | 既有受限CUA会话已被平台Stop；本角色未重试该会话、另浏览器、API或他人请求 | 只隔离官网Research“全部”目录7/18历史片；不是零命中，不是所有渠道覆盖；正常独立arXiv身份并未禁用 |
| SRC-ZAI | 官网Research首查时间排序第一屏，8/14 GLM5.3→6/16 GLM5.2已跨目标日，继续项到2025-12 | 暴露目录目标日片无条目，未把“查看更多”更老内容全抓取 |
| SRC-BYTEDANCE-SEED | Research Blog日期7/20 Seed Audio→7/7 EdgeBench；论文目录第1页1–20/247（13页）日期7/23→7/6，已到5/26，停止在第1页 | 两暴露目录目标日片无条目；不将247全目录变队列，不读其他日期材料贡献 |
| SRC-BAIDU-ERNIE | 原登记blog现返回Home，跟随真实Research链接；目录11/5→5/9跨窗，继续项至2025 | 实际Research暴露片无目标日条目；Home不冒充历史blog |
| SRC-XIAOMI-MIMO | Home Paper最新MOPD6/29，未将8个旧论文变队列；Blog标题无日期，按实际框架routes/iframe取对应页日期头；V2.6 9/22、repetition9/27；Code6/10、UltraSpeed6/8、Inference5/30；V2.5 4/22、Pro4/27、ASR/TTS4月；V2-Pro/Omni/TTS3/18、Flash2025-12；后到单cue定位[正式HSS页](https://mimo.xiaomi.com/blog/mimo-v2-flash-hss)，标题相合、日期2025-12-22 | 已恢复相关页日期均排除7/18；材料研发应用题名直接按AI for Science暂缓排除，不借Agent/Data重入；HSS正式日期已排除本补窗并解除其精确入口保留项；原/blog/blog1只保留为误映射历史轨迹，不作正式assessment的机制或价值判断 |
| SRC-MINIMAX | 中英Blog实际日期7/31 H3→6/9 MaxProof；Agent Tech Blog实际跳Code新站，HTML/Markdown索引只暴露9/19及以后；再取当前完整llms.txt，没有可用7/18历史导航 | 中英Blog目标日片无条目；不能用9月以后新索引证明7/18历史片不存在，单独隔离Agent Tech Blog目标日片。不全站查普通发布/社区应用 |

到期来源仅每日组；没有触发某个新版本/会议批次需要全组扫描，未扫描Weekly、Live或缺失Daily。上述有界检查已到停止位置，四个保留片（Google Research独立论文历史日片、Meta Research历史日片、MiniMax Agent旧历史日片、Hunyuan目录受限日片）既不支持零命中，也不支持Books、性能/安全或全渠道无遗漏断言。恢复条件是机构公开可核的7/18原始列表/公告/版本或目标历史快照；只重开对应片，不重扫本日已查片或整月。

## arXiv 窗口与主题边界

重新取官方 `https://info.arxiv.org/help/availability.html`（`ARXIV_SCHEDULE`）：公开事件含 new submissions/replacements/withdrawal notices/cross listings/journal reference，按 Sunday–Thursday 20:00 America/New_York scheduled announcements，Friday/Saturday无公告。2026-07-18 BJT从美东7/17中午至7/18中午，仅覆盖Fri/Sat，因此本自然日没有常规arXiv公告批次；不是“arXiv所有研究都无新信息”。

本次项目主题覆盖模型能力/表示/学习优化、Transformer/MoE/上下文、训练/推理/GPU kernel与通信调度、多模态生成/World Model/VLA、RAG/记忆/Agent。因该日无公告批次，官方分类列表没有应逐项处理的目标日标题段；不为制造任务量抓全月 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA，再转全量题摘队列。官方机构周六公开正文仍由上面的独立来源检查处理，不用公告空窗消除它们。

## 准入/日期代表性样本（首批已交root校准）

1. **Self-generated prompt injections in compaction summaries**，精确原页见`OPENAI_INCIDENT`。页面实际标明Incident Jul18、Discovered Aug9、Report updated Sep16。发生日期不是公开日期，不能据事故日期放入7/18候选；本角色未展开该窗外研究证据审阅，不迁移已有归属。
2. **New ChatGPT App Not Available For Enterprise Users Without Codex Permissions**，`OPENAI_STATUS`原页说明桌面登录/RBAC故障与修复状态，没有新增模型或系统研究机制、对照或可靠性边界论证；不因故障/修复标签自动纳入研究候选。状态页渲染时区不追求精确时刻，处置不依赖其落日。
3. **MiMo Humanities and Social Sciences Capability Assessment**，先前routes `/blog/blog1`→iframe `/htmls/mimo_v2_flash_model_description.html`（`MIMO_HUMAN_ARTICLE`）只是模板误映射，不能作为正式assessment正文或完整题摘。2026-11-14 07:04 +08:00按后到单cue定点打开[正式原页](https://mimo.xiaomi.com/blog/mimo-v2-flash-hss)，H1精确为MiMo Humanities and Social Sciences Capability Assessment，紧随原日期头December 22, 2025（2025-12-22）；只核身份/日期，未读取Methods作研究判断。该身份仅因正式日期在2026-07-18补窗外而关闭本窗入口保留项，不评分、不判定其机制或价值、不写Books、不扩2025归属日。跨日只定点提取[原始日期片](../daily-20260720/SUP_MIMO_EVENT_HEADERS_20261114.json)中URL完全等于此正式页的单条记录（header含同一标题/日期，原抓取sha256为a3573d34a7336b7d9d920f731e565e6db3000bb9a46130cc2ffd900c1f79e392），未载入该日其他材料；本日其他Source/Methods已验层及四个历史/平台保留片不变。root仍是唯一非作者，增量复核只在原REVIEW继续维护，年度不重计。
4. **MiMo-V2.6-Pro New Materials R&D**，Home原始标题明确为材料研发应用，按ROADMAP AI for Science暂缓范围排除，不通过通用Data/Agent章节引回。

根目录独立[REVIEW_20261114.md](./REVIEW_20261114.md)由root维护；本作者不自签PRE/POST/DAY/FINAL。至此已确认目标日候选0，不代表所有未恢复目录片皆为零；候选数量随具体新原件可重开。

## 辅助补检与局限

2026-11-14网页补检使用每源精确日同义日期（Jul 18, 2026 / July 18, 2026 / 2026-07-18 / 2026/07/18）限定官方域；Google论文加language/model/transformer主题，Meta/DeepMind限定research/publications。未发现可确认的目标日研究身份；OpenAI误中事故发生日、Status与Moonshot论坛抱怨。辅助结果仅查漏，不证明无遗漏；论坛、社媒、转载不替代原件。查询可在本次tool history复查，核心可用原件已落上述本日文件。

本作者可执行扫描和筛选已完成，当前可确认落窗且通过贡献筛选的候选0、审阅/Books均0；不作全网raw identity计数。root已在R2完成来源与DAY语义复核，不以本文件代替独立验收。没有Books改动，故无需造PRE/POST。2026-11-14 06:30 +08:00作者执行完成态SAVE/selfread及机械检查，实际FINAL仍由同一非作者维护。独立复核指[REVIEW_20261114.md](./REVIEW_20261114.md)。

## 原件封套局部修复

root指出`DEEPMIND_PUBLICATIONS`响应有Content-Encoding:gzip，本取件工具此前直接UTF8 replacement解码，导致该单一封套不可读。保留旧封套但禁作正证；按debugging-and-error-recovery暂停封板、诊断同型集合，实际本日仅此一个gzip乱码。工具已改先解gzip再严格UTF8，合成中文gzip响应回归检查通过；只新取`DEEPMIND_PUBLICATIONS_TEXT`，不重抓其他源。新响应恰为未压缩HTML，142835字符、0 replacement，实际核见7/28 Visual prompt engineering→7/15 Evaluating frontier models跨窗；该新可读原件与此前web工具所见一致，交root复核。
