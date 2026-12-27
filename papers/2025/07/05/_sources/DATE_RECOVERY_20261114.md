# 两项跨日日期的有限恢复

检查于2026-11-15 00:44–00:50 CST。只恢复2507.02001/02002精确身份的公开日，不扩其他日期/同作者Methods，不将搜索结果或月列表变为候选队列。

## 共同未闭条件

精确v1题摘见`arxiv-boundary-v1.atom`，同DOI DataCite原件中均arxiv.content/findable：2507.02001 v1 Jul01、registered2025-07-04T01:20:12Z；2507.02002 v1 Jul01 20:09:50Z、registered2025-07-04T01:20:13Z。按适用2025 schedule最早可能Jul03 00Z，最晚登记Jul04 01:20Z，整个可能区间跨两个BJT日。不能截取Jul04、用Submitted/created/ID月或SciRate日期代官方公告日。

## 2507.02001 Temporal Chain of Thought

- 完整题名精确搜索及`"Temporal Chain of Thought" "July" 2025`；索引能找arxiv、作者CV、NeurIPS2025正式论文和OpenReview精确note，但只给月份/提交日/晚会议信息。
- 官方[NeurIPS2025摘要](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d285ab51e167a923f07e6137d802305a-Abstract-Conference.html)可恢复作者/家族，后来的正式发表不回填首次公开日；未将晚稿Dynamic Context Aggregation命题倒投v1。
- 精确OpenReview note=`BDkNRlGmP9`触发SRC-OPENREVIEW，仅身份/日期恢复，不扫描会议。`https://api2.openreview.net/notes?id=BDkNRlGmP9` web不可达、curl403，没有有效JSON原件，不造空JSON；[forum响应原件](date-2507.02001-openreview.html)要求检查/登录，未给可读公开时间。不把私有投稿创建日当公开日。
- 定点Google primary搜索：`"Temporal Chain of Thought" site:deepmind.google`、同题`site:research.google`；得到Google at NeurIPS2025晚目录，无Jul03/04精确事件。猜测的Google pubs literal-slug端点curl404，未当正式源/必要原件。

## 2507.02002 Dynamic Strategy Adaptation

- 完整题名精确搜索及`"Dynamic Strategy Adaptation in Multi-Agent Environments" July 2025`、同题`"Shaurya" github`；无更早正文项目入口。v1 HTML实际公开外链只有arxiv基础设施/参考，并无已声明project链接。
- 作者本人[LinkedIn公告](https://www.linkedin.com/posts/shaurya-mallampati-4881652bb_dynamic-strategy-adaptation-in-multi-agent-activity-7347281108805332992-M9_s)可读，完整原件[author-post](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/05/_sources/date-2507.02002-author-post.html)中JSON-LD `datePublished=2025-07-05T15:12:02.196Z`。它是更晚作者公告，不证明arxiv早一天还是两天，不移动论文归属。未用opaque activity ID猜日期。
- SciRate/aimodels辅助索引标Jul04且混当前v4，只作可能公告线索，不能替primary。官方月列表精确尝试`https://arxiv.org/list/cs.MA/2507?skip=0&show=200`返回400，纠正show100后404；web对应2025-07路径cache miss。没有有效列表原件，不称已看全部月列表/零条，也没有因此建立整类关闭队列。

## 当前处置与恢复点

当前可用的同DOI联合界、精确作者公告/项目线索、会议原件路径均未闭Jul03/04跨日；这两项拟作本窗外部日期保留项，未记正式窗内候选/评分，不支撑Books/正面证据/无遗漏。待same sole实际日期独核；其余确定窗内材料照常推进。重开仅需：含精确ID的2025-07-03或07-04官方公告/日列表，或可核日期的更早作者完整正文事件。若证明实际Jul03，则交真实归属日定点去重/恢复，不读取其Methods、不重跑整月。
