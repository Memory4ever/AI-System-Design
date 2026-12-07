# 14962 多轴代表信用：完整PRE草稿

Owner `TRAIN-GRPO` / Ch33。作者已读精确v1 §4–7（Eq6–12/controlled color/Table1/limits）及Appendix M费用；原5分不改。因确认具体长期gap才深化此采用域，不要求完整附件。邻接Ch32保留score-function/baseline粒度、Ch34保留离线pair目标；此处只拥有组reward/credit，不重写diffusion路径。

现有实际差额：Ch33约137的DQO说明embedding Gram/logdet的移除边际，不确保声明的具体轴覆盖；约431的Pareto front先依偏序给credit，不是逐轴max。拟在现DQO段及其marker后、现“多样性reward还可能把任务主题差异误当解决策略差异”前插以下两段，并仅增加本人唯一末注。两肩保持原样。

## 拟插入的全部正文

需要覆盖的是事先可测的不同目标轴时，集合多样性还可以不依赖embedding体积：对同prompt的独立候选组，先在每条轴上取最高reward，再将各轴相加，而不是先给每张图合成一个标量再取最优。这样，不同候选能分别代表不同轴；在训练候选数与所评分集合大小相等且m=k≥2的简化情形（轴数D是另一维），候选i在轴d的移除边际为 `max(0, r_d(i) − max_{j≠i} r_d(j))`，只有它提高该轴代表值时才得到这份信用。减去其余独立样本的最大值可作为不依赖i的baseline，但不等后续按组std缩放、clipping和实际训练都保持原目标无偏。[多轴代表信用的受限分支](https://arxiv.org/html/2607.14962v1#S4)在更大的候选组中按子集窗口计算expected improvement，再以排除当前候选的leave-two-out基线构造各轴信用，最后才聚合；它不改变部署时的普通生成采样，也不替代独立质量验收。

这条分支的资格来自目标轴及其可测性，而不来自“更多样”三个字：信用取自已采候选的轴score，即使本组没有某轴的hard标签，dense soft score仍可奖励最好的近似代表；这不证明未见mode已创造或已超出原生成support，固定自动分类轴也不等完整语义、公平或人的身份。应联合保存轴/权重、scorer、候选组与窗口大小，并分开验pooled组成、有限批覆盖、图像质量和prompt fidelity；局部SD3.5-M三run及独立自动evaluator的一致趋势不认证未测轴或人类判断。全组rollout、多轴判分、子集信用和LoRA更新均付费，所报无部署rerank不能抹掉训练费；轴失配、候选无法提供有效代表信号或质量退步时，保留可信scalar outcome、较弱辅助项和原生成器，不由组内代表值批准缺失mode已创造或普遍覆盖保证。<!-- source-family:SF-2026-ARXIV-2607-14962 -->

## 拟追加的唯一末注

- `SF-2026-ARXIV-2607-14962` — Daily2026-07-18补Jul17BJT，精确v1 §4–7/Eq6–12/Table1/AppM；原2+1+2=5，因axis-max-before-collapse差额仅深化采用域。保独立组baseline资格、EI+L2O与实际std/clip界、固定可测轴/soft代表信号，不混hard标签与support、SD3.5-M三run自动评价和全部训练费；不授普遍公平/人类身份/创造缺失mode/通用无偏。作者未运行artifact。完整PRE、root窄位及actualPOST状态只在实际发生后记录。

尚未写Books、不请求整章锁；待same sole完整PRE。
