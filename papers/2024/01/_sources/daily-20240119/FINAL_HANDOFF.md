# 2024-01-19 Daily｜作者末轮交验

仅北京时间 2024-01-18。§3–4 当前 33 个已独立校准家族，Ch24、Ch27、Ch36 三处实际段落 POST 均获非作者确认；不要求重读已通过项。以下是最后新增的可审判题与外部限制，不是日级签字。

## 具名末轮判题

| 材料 | 实取原件、作者结论与请非作者判断的最小点 |
| --- | --- |
| N346 [MORE v1](https://arxiv.org/pdf/2401.09395v1)：首次补送，拟 2+1+2=5，仅报告 | §4.1–4.4 由 5 道 GSM8K 种子按 44 类变换制成 216 道衍生题；部分修改题意或要求不同，不能合称语义不变扰动。§5.1 对照 GPT-4 判分与人标，报告 88.76% 一致，且确有把 `X×8(Y−2)=72` 错判成不等价于 `X(Y−2)=9` 的例子。请只判断代数等价误判是否值得作为评价反例入选，不采用胜率、跨模型名次、独立样本数或单一原因。三位标注者复核与等价判分是额外成本；建议保确定等价检查或人工裁决是作者工程判断。Ch66 已有 scorer 与任务真值分责，不改书。 |
| N72 [CodeComplex v1](https://arxiv.org/pdf/2401.08719v1)：旧数据已证，是否有重要评价修订 | [OpenReview 论坛回放](https://web.archive.org/web/20240411171354id_/https://openreview.net/forum?id=8tGu1pNUnN)记录 `odate` 为 `2023-10-13T16:17:52Z`，[匿名稿回放](https://web.archive.org/web/20240411171905id_/https://openreview.net/pdf?id=8tGu1pNUnN)为 22 页，已有各 4,900 Java/Python、随机/按题划分、结构增广与去死代码；回放日和 Note 公开日不能用来定每个附件的首次上线。[GH Archive 原小时](https://data.gharchive.org/2023-12-21-7.json.gz)的 GitHub `PublicEvent` `34331034461` 为 `2023-12-21T07:49:06Z`、`public:true`；[数据提交](https://github.com/sybaik1/CodeComplex-Data/commit/804c2b95e1d425646deb0beec964544e0e390e41)实际分别新增 4,900 行。arXiv v1 Fig.1 的 `CCmp+` 是增广，不是给模型附题面；T3 新列 CoRCoD 与 CodeComplex 的跨数据比较，如 PLBART 以 CoRCoD 训练的行 78.0/72.0/61.3；T4 是另一语言条件。请判断新增矩阵是否足以作局部评价修订：不同训练/测试域与标签口径不能混，增广派生样本与母题隔离未被单独证明，表格不足以把差额归给增广或真实运行复杂度。作者建议仅可评新增跨数据测量，不重计旧数据、旧基线或程序分析保证。 |
| N79 [MCMI v1](https://arxiv.org/pdf/2401.08732v1)：建议不重计，隔离未证的首次表格差额 | [GH Archive 原小时](https://data.gharchive.org/2023-09-28-20.json.gz)的 GitHub `PushEvent` `32185240167` 为 `2023-09-28T20:43:08Z`、`public:true`，`main` 的 `head` 精确指向[教师估计与学生训练提交](https://github.com/iclr2024mcmi/ICLRMCMI/commit/d12f3542705b87083527e9042911eca5c1470c9e)；另有[当窗 02:11:55Z 的公开仓回放](https://web.archive.org/web/20240118021155id_/https://github.com/iclr2024mcmi/ICLRMCMI)显示同一 `head` 与实验目录。[OpenReview 论坛回放](https://web.archive.org/web/20240416082341id_/https://openreview.net/forum?id=yV6wwEbtkR)的 `odate` 为 `2023-10-13T16:17:52Z`，`pdate`（接受标记）为 `2024-01-16T13:16:15Z`，不能定每表首次公开。[四月会刊回放](https://web.archive.org/web/20240416051845id_/https://openreview.net/pdf?id=yV6wwEbtkR)的 §6 与 arXiv v1 实际提取正文在去页标、空白后完全相同（包括 T1–2），它是后截面，不能证明这些表已经随 `odate` 公开。机制和工件确实早于本窗，但没有当窗新增表证据足以正面入选。不重复请求现行验证入口；能取得带各版公开时点的原 PDF/公开修订记录时，只对读 §6/T1–2，核“教师准确率可降但固定蒸馏法下学生提高”是否是本窗新增评价。 |

独立复核更正 N72 表轴：上表的 78.0/72.0/61.3 是固定测试 CoRCoD、依次用 CoRCoD/CCmp/CCmp+ 训练，不是固定训练 CoRCoD。最终纳入范围及另一测试集的反向读数见[日报 §4](../../19/README.md#4-证据与知识整合)，不重计旧数据。

公开 Note 的 `odate` 与录用 `pdate` 按 [OpenReview 官方字段说明](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public)分开；原站当前验证页与公开 API 返回 403 后未继续尝试。Git 仓创建或提交时间本身不证明公开；这里采用原小时中确切的公开 Push/PublicEvent，并与固定提交内容交叉核对。

## 覆盖停止点

- 每日源逐行核于[日报 §2](../../19/README.md#2-来源覆盖)；原榜已结算三栏、页端和所列主题，未把 642 条变成全文队列。公司实取页端、日期不足和恢复条件见 [DISCOVERY](DISCOVERY.md#公司目录停止点本窗重算)。只有已在 §2/5 隔离的同期目录、载荷历史缺口；暂停来源不访问，不复用 Catchup 或邻日候选。Qwen-VL-Max 留 01-18 体验开放公示，不立技术候选或可比 benchmark。
- R614、N290、R534、R586、R623 已按非作者具名校准修订排除结论；末轮 N39/N60/N353 已吸收。N141 和 N2 用实际原件结算，如 DISCOVERY 所列。未决可执行审查只把 N346 和 N72 的新增窄判题送本次日验收；N79 只需照此检查隔离边界，现有材料不支撑新候选。不等同外源覆盖无遗漏或作者代签 §6。
