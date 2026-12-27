# 2025-11-08 必要局部反侧与日期终点

作者Noether。以下都是本日定点原读取，不以机器检查授语义通过。

## ThaiOCRBench纠错

官方[当前abs](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251108/thaioCR-current.html)注明corrected Table2/Gemma deletion；history v1=`Thu, 6 Nov 2025 15:57:39 UTC`、v2=`Fri, 7 Nov 2025 04:50:48 UTC`、v3=`Thu, 4 Dec 2025 10:03:25 UTC`，均为submitted，不授public。后来的修订信号必须约束原命题，但不变成08新release。

必要[原v1 Table2/§5.2](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/11/_sources/daily-20251108/nov08-thai-v1-delta.txt)及[v3 Table2/§5.2](./nov08-tail-judge-thai-core.txt)已实际对照：v1表total G27 deletion61.69、Q32 28.17，但prose却把Q32值归G27并称最少；v3改total G27 42.38、Q32 28.57，主解释改为G27最高/omission更多。v3邻接Discussion仍称Gemma更少deletions，未完全消除正文与表格冲突。

因此不采用“Gemma遗漏最少/稳定保守”的定量/概括，不使用旧total，不由此授整个benchmark无效。其他结构与脚本评价潜力保留，但版本与日期明确隔离。最小重开为作者修正相冲突prose、明确哪组count支持拟用结论及精确首次公开/修订事件落窗；不重复索取整篇全部附件。

## Slate judge决定段

2511.04541v1原§2–4已读，见[原响应](./nov08-tail-judge-thai-core.txt)。采用方向是内部coherence不必等于外部user preference fidelity：pairwise顺序交换、四模型投票后，高transitivity仍可伴近random asymmetry；近同排序任务弱，低相似选集较易。用户utility来自ratings/click/order proxy，不能直接声称真实人的所有偏好或World Model动力学。局部反侧有潜力，尚未落窗，不关闭为“纯推荐应用”，不强造Books缺口。

## 有限first-public恢复

- 首批六篇当前abs均实际200、仅v1且未见页面withdraw/corrected/erratum标记；6个原文件current-03945/04063/04117/04214/04215/04228.html保留完整bytes。这里只证明当前可见信号，不是全部版本/全站未纠错。
- 2511.04214、04228、03945精确标题+November2025 query实际只得到提交日期镜像/月份或同名不同家族C2C。见[实际查询](./nov08-tail-precise-date-core.txt)。镜像不是public证明；C2C的2510.03215不与2511.03945合并，不读转载扩队列。
- DartQuant官方作者repo身份与forum LfcfwlLCHM已恢复，THG forum3cYcUmcDhU已恢复：[发现](./nov08-tail-decisive-find.txt)。API2精确notes各一次实际403，原JSON分别[dart](./dartquant-openreview-native.json)、[THG](./thg-openreview-native.json)，没有public字段。停止，不以pdf搜索“last year”或会议月份授日期。
- Nested已有两次直连/浏览器失败与forum/API403停点不重试；精确GoogleResearch Nov7社交公告query无可靠原公告，不从空搜索授无事件。当前Google11月官方目录仅能证明blog日期Nov7，不能补timezone/时刻或首次正文版本。
- 官方availability实际本日重新读：moderation可1–4日或更长，ID随announcement分配、不能backdate；Sun–Thu20ET公告，Fri/Sat无公告。zoneinfo换算11/06 20:00 America/New_York=11/07 09:00 BJT（起点），11/07/08没有常规公告；本日仍不凭schedule替单篇生成精确timestamp。历史异常/作者早公开未知。
- 收窄原Atom当前comment轻量检查未见withdraw/corrected/erratum/revised文本；与单篇current标记检查区分。晚ID10664/10665/11621、Oct提交但Nov编号04689/04694/04703体现提交与公开可能错位，不能根据submitted槽强称全部落窗。

## 本窗终态保留的界线

原列表潜在方向保留在[TAIL_SCREENING](./TAIL_SCREENING.md)和[ORDINARY_SCREENING](./ORDINARY_SCREENING.md)，不是确定候选；不用于正面证据/Books/无遗漏/安全保证。最小恢复为精确稿官方公告、实际first-public上下界完全落窗，或本窗重要修订的内容差额与日期。现有原题摘可复用，重开只读必要机制/限制；不存在让所有potential继续全实验的自动队列。

未改Books或shared state/index。准备正式V3报告前还需把来源尾项实际停止与ordinary核验状态写清；独立校准/日级复核仍由非作者执行。
