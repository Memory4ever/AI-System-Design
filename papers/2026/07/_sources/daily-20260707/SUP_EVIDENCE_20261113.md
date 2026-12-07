# 新增必要证据与Books比较

## Global Workspace（2+1+3=6）

原件：Anthropic [Blog](https://www.anthropic.com/research/global-workspace)及[论文](https://transformer-circuits.pub/2026/workspace/index.html)，均Published July 6, 2026。采用本日保存`SUP_GLOBAL_PAPER.html`的Methods、The J-space mediates internal reasoning、J-space ablation leaves most capabilities intact while impairing internal reasoning、Limitations and open questions；当前原件未显示撤回/勘误标记。不声称恢复了July6网页的逐字历史快照。

标准审阅：跨prompt、source/target token平均残差到末层的Jacobian，接模型unembedding，形成token-indexed readout；它不同于直接logit lens，也不等于用output distribution训练的tuned lens。向量过完备，可span整个residual；J-space定义为稀疏非负组合形成的cone集合，不是普通固定低维子空间。Readout先提出中间概念，随后coordinate swap/ablation检验实际作用。50个两跳题中三Claude4.5模型的swap成功率分别54/70/70%，说明局部可操纵性而非普遍可控；中间概念swap比答案swap较早起效用于检查直接偷渡答案的替代解释。另90题的probe分解及clamp对照支持局部中介解释，不等全部思维已被读取。

Top10方向的层带消融专门排除clean-pass输出top10，以减轻直接损害输出的混淆；十四任务显示内部多步推理与普通分类/文本预测有选择性差异，显式CoT数学任务相对更稳。这个结果不证明所有任务均按同一flexible/automatic规则划分，任务选取及workspace层带仍有post-hoc成分。方法需activation/梯度、平均Jacobian、稀疏分解和干预回归；生产模型参数规模、硬件、precision、输入输出长度、batch/concurrency/SLO、完整计算成本为Not Disclosed或此处不适用，不把有限能力实验写成系统净收益。原文的token词表限制、bag-of-concepts缺绑定关系、不可解释readout、早层可见性及架构/规模/训练阶段未知均保留；读不出不等没有，能翻转不等真实/安全，无主观意识结论。

拟Books：**已有覆盖**，唯一owner `WORLDVIEW-REPRESENTATION`，[Ch5](../../../../../books/part-01-worldview/05-what-neural-networks-learn.md)当前716–721行已在同一段明确承载Jacobian调整的layer-to-output近似、activation swap/ablation/modulation、readout与intervention同链及一阶/跨context/token-indexed/模型范围限制。其前段是归因与真实干预分责，后段723–727讨论平均Jacobian偏好而非真实workspace证书；邻接Ch4目标/泛化与Ch6content routing不需改写。正文并未承载本论文全部新实验，因此NC只覆盖上述采用的机制/边界，不宣全部J-space现象、alignment监控或reflection训练已整合。本次未发现必须补入的新长期设计缺口，不为实验证例数量制造diff；未申请Books写位，也不写review注。未采用论文安全监控保证/训练recipe，故不扩该域深审。

## arXiv具名日期组合试验

`2607.03050v1` [ABS](https://arxiv.org/abs/2607.03050v1)唯一v1提交2026-07-03T07:41:00Z，正常公告最早界2026-07-06 08:00 BJT；官方availability同时列Jul03假日，延期只可能更晚，不证明实到。`SUP_ARXIV_03050_DATACITE.json`精确DOI `10.48550/arxiv.2607.03050`，client relationship=`arxiv.content`、state=`findable`，registered=`2026-07-07T03:58:02.000Z`，最晚界Jul07 11:58:02 BJT。整个区间跨Jul06/07，不能用该合法组合限定Jul06，不把created改名announcement。结果只识别此类submit-tranche恢复的失败模式，不否定其他可满足同日界的组合，也不授本窗零公告。

本窗`registered:[2026-07-05T16:00:00Z TO 2026-07-06T15:59:59Z] AND prefix:10.48550`的DataCite查询返回total0；这是登记发现切片，不是arxiv公告完整性。官方API按12相关分类、submittedDate Jul02 18UTC～Jul03 18UTC返回378个身份，属于宽NAV，未作为逐篇题摘队列。官方日页两种日期格式未返回可读清单、CL全月1833仅无日头NAV；缺少实际Jul06公告slice，不以旧1295/42或当前版本替补。

## EdgeBench日期冲突

论文题摘潜在贡献已通过首批校准；但Seed目录Jul6、精确v1仅submitted Jul6 14:39:22 UTC、作者项目页明示July2、Blog明示Jul7，不能从目录/提交日期认定Jul06首次正文，也不推翻旧候选。已取得相互冲突的三个必要官方入口；没有可验证的早项目正文/修订历史证明来区分本次事件，因此本窗保留为不支持候选、评分、Books或覆盖正面断言的外部保留项。恢复需求为作者可归属版本的首次正文公开日期，或可证明Jul06独立实质事件的官方公告/版本说明；仅重新取相同当前页面不解决冲突。不扩科学任务研究。
