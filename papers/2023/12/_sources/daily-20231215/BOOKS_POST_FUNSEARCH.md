# 2023-12-15 FunSearch 独立写后核验

复核者：Codex（未写本日报或目标书段）。只核 [PRE](BOOKS_PRE_FUNSEARCH.md) 授权的实际 Ch79 单段，不重新审报告证据或领域成果，不代 §6。

结论：通过

- `AGENT-PLANNING` [Ch79 反馈复用与 incumbent 接受权](../../../../../books/part-07-agent/79-planning.md#反馈复用与-incumbent-接受权) 的实际 diff 新增一段，唯一 `SF-2023-DOI-10.1038-S41586-023-06924-6`。前接原候选谱系与经验归属，后接原局部早筛和完整评价的分层。两侧原文、证据引用和退路不变。
- 新段把 evaluator 的入库资格与下一轮提示的选材分开；固定 skeleton 与冻结生成器没有变成模型训练。按[作者接收稿 A.1、F.2–3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/Mathematical-discoveries-from-program-search-with-large-language-models.pdf)，各组分开演化但周期性以强组候选为低分组重置种子；段中的「周期性迁移」仅指这类重置，并非所有程序连续交换。提示可组合多个已评价例子，不意味每一轮必然优于仅保最优。
- 评分签名只描述受测输入，未解释成函数等价。实际段保独立输入、资源上限、评价失败和搜索成本；没有将生成程序入库当生产执行授权，也没有纳入数学结果、保证全局最优或宣称可泛化部署。Ch15/Ch79 的 `git diff --check` 无输出。未改共享文件或日报状态。
