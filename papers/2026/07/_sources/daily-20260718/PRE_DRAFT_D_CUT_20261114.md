# D-cut：Ch48 非预见性窄增量 PRE 草稿

只拟修改 `INFER-SPECULATIVE-DECODING`，`books/part-05-inference-system/48-speculative-decoding.md`。V1两段PRE因重复既有horizon/slot选择偏置而被sole否决，未写Books。V2只在现有SF-2026-ARXIV-2610-28619公平bit horizon反例段之后、“把线性 draft 扩成树”之前追加一短段及唯一末注，无标题/重排/其他owner写入。Ch47开篇paging与逻辑映射、Ch49开篇execution plan职责已读，cache布局与kernel不移入Ch48。

作者已完整读适用Books指令：ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE和本日checkpoint。亲读Ch48当前Exact Acceptance至Lossless语义段、相邻机制/跨章节交接；未重审其他日期来源。当前尚未请求root窄位，未修改Books。

## V2拟采用完整正文（一段）

这里的“事前”还可细化到每个待接纳位置，而不必整轮只能用一个固定预算：把位置 k 的置信分数错后一位、只读此前 proposal，仍不足以保证资格不看当前 token，因为从整块分数事后选择 K 时，当前 token 可经子孙分数改变 K，再反过来决定自己是否被保留。一个条件式做法是按前沿逐步、不可撤回地接纳，未决定祖先前不暴露子孙分数；另一个是由旧历史在当前块抽样前固定 K，再按 shifted scores 分配，并让请求间抽样随机性独立。[D-cut Appendix B](https://arxiv.org/html/2607.14647v1#A2)给出这两条非预见性路径，但前者可能错过后续预算最优点，且主实验的 deterministic drafts/target-only verification不等通用随机proposal的RS实现已验。不能只由“分数未读当前token”或“接受公式未改”认证最终分布；未闭合时保原固定预算验证或target-only。 <!-- source-family:SF-2026-ARXIV-2607-14647 -->

## 拟追加唯一章末审阅注

- 2026-07-18 遗漏补查，D-cut `2607.14647v1`：仅采用Appendix B中shifted score经事后K回流及causal frontier/history-fixed K两条非预见性路径；§2–4/App C–D限定deterministic/target-only实验。未声称通用RS或artifact已复现；same sole PRE/actualPOST只以本日REVIEW实际记录为准。

## 证据与差额

V1差额定位错误，sole实际核出当前Ch48已有fair-bit horizon、slot先接纳、proxy/fill及selection-induced q。作者现已亲读313–363周围正文，复用这些已有条件，不重写.55反例和全费段。仅留下“shifted独立仍因全块事后K回流”的小差额，以及可在当前已暴露前缀内causal接纳、不必整轮预算一开始完全固定的细化。没有纳入D-cut吞吐宣传，验证成本主线仍留现有调度段。

本人已核精确v1 §2–4/Table1–2/App B–D。Appendix B：inclusive/current-proposal retention使.5→.55；shifted alone不够，需要causal frontier或history-fixed K，独立请求proposal randomness；early-stop不保证budget全局最优。主实验8×H20/H800、256题、输出上限2048、并发4–64主32、prefixcache/async关、piecewise graph，作者测试不等生产或本地复现。
