# 2023-12-15 FunSearch 独立证据和写前核验

复核方：主对话（非日报作者）。只审报告已纳的通用候选搜索，不采用领域结果。核 [DeepMind 当日作者页](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)和[作者接收稿](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/Mathematical-discoveries-from-program-search-with-large-language-models.pdf)的 Fig. 1、Methods/Extended Data Figs. 2–3、Supplementary A.1 与 F.2–3。作者页 2024 追记不用于本窗。

- 生成器冻结，只改骨架允许的函数；独立 evaluator 运行、得评分及通过条件后才将候选回灌。多个种群分开更新，偶尔用高分解重置低分种群，不等永不共享；库内按可见输入上的评分签名聚类，同签名不代表程序全函数等价。下一轮可组合多个经验，而不是把唯一 incumbent 原封不动反馈给模型。
- 补充消融只支持回灌、骨架及多种群对所测任务的收益：单种群仍有簇多样性，五个种子的对照不能支持保证全局最优。只把程序有效性限定在实际运行的检查器、输入和资源条件，由独立留出另验迁移；生成、失败运行、多种群保留、验证与重复搜索均付费。
- 唯一 owner 为 `AGENT-PLANNING` [Ch79](../../../../../books/part-07-agent/79-planning.md#反馈复用与-incumbent-接受权)。置于当前「候选程序不断改写时，反馈还需要可归属的谱系」之后、早筛与最终评价分层之前。现有正文已有反馈来源和状态分层；只补评估如何写更新权、如何用若干种群的经验组成下一轮提示。已有章段不提供生产执行授权，本次不把它授给生成程序。实际写后另由非写入者检查。
