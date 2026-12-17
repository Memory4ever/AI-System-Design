# 2023-12-02 Daily：四项精确版本差分复核

复核者：主对话，非日报作者。12-01 BJT 的实际 Replace 栏由 [同期右缘](https://web.archive.org/web/20231201152911id_/https://arxiv.org/list/cs/new) 与 [作者版史](ARXIV_SUPPLEMENT.md#早稿截止与-replace-优先项)定位；独立取回以下八个准确 HTML。只判断本轮增量，不重审父稿全文、重评分或签报。

| Replace | 独立决定 |
| --- | --- |
| R602 PassUntil [v1](https://arxiv.org/html/2310.03262v1#S4.SS1) → [v2](https://arxiv.org/html/2310.03262v2#S4.SS1) | **重要纠错**。旧 Theorem 1 称 r/K 无偏，却只用了 `E[K]=r/p`，不能把 `E[1/K]` 换成 `1/E[K]`。新 Theorem 1 指未截断、独立定常 Bernoulli 试验直到 r 次成功的 MLE，实践封顶仍在；只有上限前刚达 r 次才是完整停止统计，不能把所有到 cap 的失败题当无偏零或剔除后复用旧推导。随机猜中底噪和解码协议是两个独立限制。Ch66 已分固定预算失败和继续运行未决，也保重复试验标注；若书稿采用精确这一估计量，才值得把 MLE/无偏区别再放入章节。本次纠错保持日报，未改书。 |
| R614 Context Utilization [v1](https://arxiv.org/html/2310.10570v1) → [v2](https://arxiv.org/html/2310.10570v2#S4.SS2) | **有实质新增证据**。v1 已有移位及随机填充对照，不重计；v2 额外有 MiddleSum，按参考摘要对齐的最早显著来源位置筛选自然文档，并分别与同样本量的完整数据取样参照比较。五组长摘要源与选样窗口明确；Llama-2-13B 的该比不是等内容换绝对位置，也不是内部 attention 行为；筛选使用参考和代理，域和难度仍混杂。可写修订证据，Ch22 已讲可用上下文与真实读出区别；不从这个较弱对照推出通用长度阈值。 |
| R625 CaRot [v2](https://arxiv.org/html/2311.01723v2) → [v3](https://arxiv.org/html/2311.01723v3) | EMA teacher 与分类/校准的中心设计仍在，补读主要见 ensemble 动机、记号/标签平滑说明和更明示的参数选择。没有找到可把这些变化归因为另一项独立校准结果的控制。说明改进不作为当日新方法，不将教师参数记号改动解释成实际模型更新。 |
| R654 Reward Models Under Shift [v2](https://arxiv.org/html/2311.14743v2) → [v3](https://arxiv.org/html/2311.14743v3#S4.SS1) | 报告是否代表现实的警告收紧，但实验仍是原来的 Summarize from Feedback 上指定 reward model、文字扰动和 selective trade-off；logits-only 才可用的管线有边界，不能声称训练数据距离已比较。此回执留具体解释纠正，不重计原模型或实验；如后有真实分布漂移受控实验才开新差额。 |

其余已比小修订保持作者记录，后续日级复核须检查重要信号、代表排除、证据和 Books 处置。本轮未运行模型或重新统计其数据，不授权延迟、安全及跨域保证。
