# W06：日级复用与旧稿隔离

周日汇编日为 `2025-02-09`（ISO 2025-W06），来源窗为北京时间 `2025-02-02` 至 `2025-02-08`，首尾均含。核对以下七份文件的标题、V3 窗口、`完成` 及 §6 `通过`，逐日引用而不重跑全组。本周作者没有重签这些 Daily 的独立结论。

| Daily | 来源窗 | 原始记录 | 日级独立复核和 Books 落点 |
| --- | --- | --- | --- |
| [02-03](../../../02/03/README.md) | 02-02 | [screening](../../../02/_sources/daily-20250203/screening.md) | `/root`；[§6](../../../02/03/README.md#6-复核) 核定相邻日、排程及点查边界；无候选和写入。 |
| [02-04](../../../02/04/README.md) | 02-03 | [Discovery](../../../02/_sources/daily-20250204/DISCOVERY.md) | `/root`；[§6](../../../02/04/README.md#6-复核) 检查已有原榜、逐案审阅、Ch14/Ch45 写后核对。 |
| [02-05](../../../02/05/README.md) | 02-04 | [Discovery](../../../02/_sources/daily-20250205/DISCOVERY.md) | `/root`；[§6](../../../02/05/README.md#6-复核) 独立复算精确 DOI，定点验证 v2，检查 Ch12/Ch66/Ch82 写入及 Ch79 已有覆盖。 |
| [02-06](../../../02/06/README.md) | 02-05 | [Discovery](../../../02/_sources/daily-20250206/DISCOVERY.md) | `/root`；[§6](../../../02/06/README.md#6-复核) 区分 535 条榜单位置与本日候选，核对 Ch36/Ch48 写入；不签未恢复的修订榜。 |
| [02-07](../../../02/07/README.md) | 02-06 | [Discovery](../../../02/_sources/daily-20250207/DISCOVERY.md) | `/root`；[§6](../../../02/07/README.md#6-复核) 核首发与实质修订及 Ch29 写入。 |
| [02-08](../../../02/08/README.md) | 02-07 | [Discovery](../../../02/_sources/daily-20250208/DISCOVERY.md) | 主智能体；[§6](../../../02/08/README.md#6-复核) 全部候选家族与两处写后核对（Ch55/Ch36），Ch45 已有覆盖；不签其他类别修订。 |
| [02-09](../../../02/09/README.md) | 02-08 | [Sources](../../../02/_sources/daily-20250209/SOURCES.md) | 主智能体；[§6](../../../02/09/README.md#6-复核) 冷启动语料/视觉深度 autocast 两项只留日报，不外推学生或服务质量。 |

## 旧稿

`git show 2040758:papers/2025/weekly/2025-W06/README.md` 的窗口是 `2025-02-03～2025-02-09`。不继承其 census、旧评分、完成声明、旧章节号或日期归属。旧稿只用作版本/标题定位和具名差额线索；已验收 Daily 的同事件不回流 §3，例如精确 v1 OmniHuman-1 (`2502.01061`)、FastKV (`2502.01068`) 使用来源日 02-04 的 02-05 Daily；SmolLM2 (`2502.02737`) 与 Gemini 2.0 API 组合变更使用来源日 02-06 的 02-07 Daily；CTRL (`2502.03492`) 使用来源日 02-07 的 02-08 Daily。按精确 arXiv ID 与七日候选表及发现记录交叉比对，身份在正文或 `_sources` 出现不自动等于已审候选；补查从差额而不是旧候选数开始。旧稿攻击复现与对抗段落不迁移。

第二次对照扩到旧稿 `Full Source Review` 的 arXiv ID，而非只读末尾 `Sources`：Preference Leakage (`2502.01534`) 与 Rollout Roulette (`2502.01618`) 均已在 [02-05 Daily §3–4](../../../02/05/README.md#3-候选与判断)完成，不重列 §3。前者实际 Books 落点是 [`PLATFORM-EVALUATION-SYSTEM`：先核局部比较的来源、顺序与质量差额](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先核局部比较的来源顺序与质量差额)：固定学生底座和指令对合成教师与 judge 交叉比较，独立质量锚区分来源偏差与真质量；不是为本周追加的书稿。

## 日源缺口的重开判据

- 混元整源与已暂停的单一 Google/OpenReview 家族是执行授权边界，不作新请求、镜像、替代或补证。其他 Google 家族及具名 Analytic-Precond 不是同一范围。
- 逐日继承 Z.ai 当前入口、历史目录与独立复核的差别；已见的仓库/发布说明只能证明具名切片。继续判断是否有目标 02-02～08 的第一方原目录或具名正文，不扫其余每日源。
- arXiv 02-03 宽榜有 `405` 个全 CS 与 `62` 个 `cs.AI` 位置未恢复，彼此可能重叠；02-04 原榜可见 `575/962`；02-05 只恢复 New/Cross；02-07 只恢复 `cs.CL` 的 57 条 Replacement。按各日报 §5 仅定点核能标识受影响主题或精确版本的证据，不能用旧周样本、现站提交元数据或公告日历替代分节覆盖。02-02 与 02-08 的例行公告停止也只解释 arXiv 日程，不等于其他来源停发。
- 具名差额：Constitutional Classifiers、Meta Frontier AI Framework v1.1、窄精度 BFP、Analytic-Precond 与 LIMO 较早同稿；分开处理日期、版本、贡献与是否已审。LIMO 已有周内有效公告日与独立审阅；02-05/02-06 的同周先后线索不产生第二次采纳，也不擅改 Daily 日期。

### Meta 原件恢复

[02-05 Daily](../../../02/05/README.md#5-缺口与下一步)保留精确版文书缺口。[同期官方发布](https://about.fb.com/news/2025/02/meta-approach-frontier-ai/)的源记录 `2025-02-03T20:00:51Z` 为北京 02-04。原 PDF 链接现时 HTTP 500；已取得 [2025-02-13 10:56:20Z 对 Meta 官方文件的同期捕获](https://web.archive.org/web/20250213105620id_/https://ai.meta.com/static-resource/meta-frontier-ai-framework/)：先解开 HTTP gzip 响应，PDF 14,652,734 字节、21 页，SHA-256 `9fa301dfb67bf8d392abda13a2466358ffde756f14a9d55e4fe2d95f7cfecc21`。用 pypdf plain extraction 加 NFKC 去字体拆空格：第 1 页确为 v1.1，第 12–13 页核到 Risk Thresholds / Table 1 和停止开发、暂不发布的不同处置。后版[官方 change log](https://ai.meta.com/static-resource/Meta_Advanced-AI-Scaling-Framework-v2#page=44)只辅助确认这些处置后来被改写，不能回填后版能力域或给落实成效。证据是作者治理声明及最近同期版，不认证首发当天文件逐字相同，不采风险领域内的操作信息。
