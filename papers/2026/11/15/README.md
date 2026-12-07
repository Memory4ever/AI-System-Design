# Daily Research — 2026-11-15

**规范：** V3
**窗口：** 2026-11-14 ～ 2026-11-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-19T22:03:37+08:00

## 1. 结论

本窗没有已确认通过贡献筛选的候选。可核验的当窗事件为Kimi Code 2.6.2：六条release说明均已读取，其中媒体上传状态校验的具名正确性信号另经PR与精确差额核验；它恢复既有适配器语义，不支持新的长期系统机制，因此不纳入候选、不评分。不能据此声称所有机构当日均无进展。

已复用原38组抓取，完成现有目录的日期停止和必要增量恢复；没有把全年feed、年级Pubs或arXiv旧日组计作当日命中。确定候选0，候选证据审阅0，Books修改0。Qwen正常公开目录后来恢复为中英各41条，限定本窗检查已完成；仅目录范围，不声称全机构无遗漏。Meta动态目录、Google Pubs日级资格以及既有受限Hunyuan目录三项作为本窗终态保留项隔离，不作为零命中或无遗漏的证据。独立日级复核通过，没有尚未处理的普通研究或Books待办。

## 2. 来源覆盖

原始URL、状态与抓取时刻见同名 `REQUEST_*.json`；压缩响应为 `RAW_*.gz`，集中于[本日原件目录](../_sources/daily-20261115/)。复用2026-11-15原件并定点续查；详细实际停止依据、动态恢复与筛选见[单日恢复记录](../_sources/daily-20261115/RESUME_20261119.md)。这里只报告已处理的入口，不外推机构全部渠道。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research为403；官方news RSS成功1387条，最新Nov13 15:00Z即北京时间Nov13，停止feed | 已检查 | Research入口不可用；feed边界之外不作无遗漏保证 |
| SRC-ANTHROPIC | Research实际Most recent列表，209 articles，首Nov13→Nov9→Nov6；停止首屏，非featured或更新时间 | 已检查 | 无 |
| SRC-GOOGLE-AI | Research Blog首屏Nov13→Nov11→Nov9；DeepMind月级首屏相关五项核原文：Hydrogen Nov12、Carbon/Robotics/AlphaProof Nov10、Omni Nov5；科学应用范围外。Pubs首屏15项仅年份，共779页，不扩扫旧年目录 | 受阻 | Pubs不能据年份确定本窗公开资格，见§5；其他已核入口不受此限制影响 |
| SRC-META-AI | Research HTTP200仅动态壳，没有可核验的日期列表 | 受阻 | 本窗研究目录及必要文章身份未恢复，见§5 |
| SRC-QWEN | 同正常公开v2目录于Nov19 21:53:48的新请求恢复中英各41条，唯一November条目为Qwen4-Max Nov16，其他项均早于本窗；[原始记录](../_sources/daily-20261114/REQUEST_qwenapi.json)及同目录RAW/_zh保留。仅核身份/日期，不读窗外论文内容 | 已检查 | 该正常目录41条的Nov14限定窗口检查已完成；仅目录范围，不作全机构无遗漏保证 |
| SRC-DEEPSEEK | 官方news及研究索引，最新分别Sep10/Jun24，后续更早，首屏停止 | 已检查 | 无 |
| SRC-MOONSHOT | 真正/blog列表最新Oct24；org API43仓一页，只作线索；kimi-code release首20项，2.6.2落窗，下一2.6.1为北京时间Nov13；完整六条筛选 | 已检查 | 无；未把repo updated_at当发布 |
| SRC-TENCENT-HUNYUAN | 继承已明确受限的Research目录；本次未重试、未换reader或API绕行 | 受阻 | 受限目录本窗覆盖，见§5；不泛化为整个机构不可检查 |
| SRC-ZAI | Research最新Aug26/14，release最新Aug26/18，停止有序首屏 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | Blog最新Nov9；论文第1/13页最新Oct25→Sep28→Sep1，停止有序窗前页，不遍历Science论文 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 迁移后Research目录Featured Nov11；All列表随后Nov9/Nov5，停止窗前 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | 首页8篇Paper最新Jun29；15个Blog中14个主线项逐一核公开页面/所指iframe日期，最晚Sep27；其余材料科学应用题名明确范围外 | 已检查 | ASR/TTS仅April月精度，整月均窗外，无需补造日级日期 |
| SRC-MINIMAX | 英/中Blog最新Nov11/Nov10，后Oct22；Agent目录最新Nov5，停止有序首屏；WebPage.dateModified不当公开时间 | 已检查 | 无 |
| SRC-ARXIV | 官方公告规则纽约周五/周六无常规公告；北京时间Nov14对应其周五至周六，cs.CL recent最新Fri13组作有限交叉核查；规则跨分类，不重扫各分类旧组 | 已检查 | 仅常规公告域，不证明各作者原稿渠道零发布 |
| 表外：[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases) | 首20个release及2.6.2完整六条；#4905具名正确性信号定点核PR/精确差额，与SRC-MOONSHOT同一事件不重复计数 | 已检查 | Windows现场400未归因、未复现；不支持生产可靠性保证 |

没有新触发需扫描的固定按需来源。Kimi Code官方release/PR为表外具名原始材料，已定点处理，不因它扩扫每周工具链来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |

本窗确认入选家族为0；Kimi Code 2.6.2贡献筛选排除，不为填表而评分。日期未能确认或目录未恢复的材料不先列确定当窗候选，亦不算零命中。

## 4. 证据与知识整合

### [Kimi Code 2.6.2](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.6.2) 的有限正确性核验（筛选排除）

精确release `published_at=2026-11-13T17:20:51Z` 对应北京时间Nov14。六条分别为可选搜索/反馈endpoint、反馈附件和metadata、长session重开加载、媒体上传状态校验、面板live更新及笼统交互修复。它们不是因patch版本号被排除，而是说明与已核代码尚未支持需要改变本书解释或设计选择的长期增量。

对[#4905](https://github.com/MoonshotAI/kimi-code/pull/4905)，复用[原独立复核R3](../_sources/daily-20261115/REVIEW.md)所核的[90d8e31精确差额](https://github.com/MoonshotAI/kimi-code/commit/90d8e31ba34eef50d25b9e8020501c4e46a59d9d)，本次作者另读官方PR正文。修复前文件HTTP上传成功且含ID便生成引用；修复后先统一检查 `extract_status` / `status`，拒绝失败、未就绪和空ID；无状态的非空ID兼容响应保留。既有成功缓存与失败降级未改，不能把成熟的“验证后缓存”原则算作新机制。

PR区分代码级问题与原Windows现场400，后者尚待现场响应；Windows未实跑，回归测试是作者自报、不是本日报复现。此次仅关闭本地适配器修复的准入判断，无性能或生产可靠性泛化。没有候选需要Books采用，未写书稿。

## 5. 缺口与下一步

本窗没有尚可执行的普通研究或Books待办。以下为独立复核确认的本窗终态保留项，不支持正面候选、Books、无遗漏、性能或安全保证；恢复只重开受影响源/材料，不重跑整月或年度。

- **Meta动态Research目录**：[入口](https://ai.meta.com/research/)。现有响应不能恢复当窗条目身份与日期，需要正常可见目录、官方历史列表或具名原文；取得后仅定点核Nov14。不把HTTP200壳当零命中。
- **Google Pubs日级资格**：[入口](https://research.google/pubs/)。原列表仅年份且779页，没有可用日级公开过滤/停止依据；不把年份或arXiv周末规则套到独立原稿。需官方当日列表/日期快照或具名原文公开记录。保留首屏所见身份以便定点恢复，不将年目录展开逐项队列；Research Blog与DeepMind原文已核的日期结论保留。
- **Hunyuan受限目录**：[官方Research](https://hunyuan.tencent.com/research)。遵守既有访问限制，未重试或绕行；需要用户恢复正常访问，或官方当日列表/公开原文替代件。只从本窗目录停止点重开，不宣布整个机构不可访问。

窗外发现的MiMo等材料仅供日期排除，不在本次授权中补审其真实归属日；没有恢复年度补查。

Qwen4-Max的Nov16目录日期仅为窗外恢复线索，不计本窗候选、不评分、不开展内容审阅。Qwen旧年份误抄、40条滞后与本次41条实际恢复的差异保留在[恢复记录增量](../_sources/daily-20261115/RESUME_20261119.md)，不重写旧原件或旧停点。

## 6. 复核

复核者：`/root`（非本报告作者）；原sole `/root/nov15_daily_sole` R1–R4中未变化的原件预核及#4905精确差额复用。

结论：通过

详见[独立复核记录](../_sources/daily-20261115/REVIEW.md)：R5–R7实际核查全部来源的查询/停止与主题边界、Kimi六条完整排除及具名正确性信号、全部拟入选0与Books零写入。其他窗外条目按来源、日期和范围分层复查，不声称重读全部旧附件。复核发现Qwen v2年份误抄，作者按原JSON纠正为2026并读回；旧page_config仍为2025。后来同正常公开目录恢复41条，root已独立核原件身份/metadata并确认本窗无条目，窄复核关闭该目录限制，其余三项精确隔离和技术层不变。V3格式/一致性校验、本地Markdown链接与`git diff --check`通过；机器检查不替代语义复核。
