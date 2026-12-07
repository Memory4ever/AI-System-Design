# Astra 第二意见 I：限定新增推导

日期：2026-11-17。结论：**Required = 0**；两项措辞 Optional 均由 root 采纳并已独立窄读回，无未结项。此收据只覆盖下述差额，不授 Ch66、Ch72、Ch81、Ch82 全章或全书通过。

## 权限与实际读取

完整读取实际 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；`docs/LEARNING_STATE.md` 仅顶部 1–8 行。Research 保持暂停。使用 using-agent-skills 的范围和验证约束；未派 agent，未写 Books、共享 State、todo 或索引，未 stage/commit/push。

逐一读取完整 unified diff 及必要双侧上下文：

| 文件 | 本轮对照基线 | 实际差额 |
| --- | --- | --- |
| `books/part-06-ai-infrastructure/66-evaluation-system.md` | `/private/tmp/ch66-a-review-gRiB03lf/baseline.md` | 9 hunks |
| `books/part-06-ai-infrastructure/72-security.md` | `/private/tmp/sem-ch72a-20261117-mgWEX1/ch72-baseline.md` | 5 hunks |
| `books/part-07-agent/81-workflow.md` | `/private/tmp/books-ch81-independent-JrV6hW/81-before.md` | 3 处编辑合并成 2 hunks |
| `books/part-07-agent/82-multi-agent.md` | `/private/tmp/sem-ch82-20261117-YrM208/ch82-baseline.md` | root 追加授权的 2 hunks |

只为新解释中的具体对象核验三个 primary 的必要段落：HAT §4.1、OPE 两通道 §2、calibration replay §3/§6；没有重做全量论文审查。其余判断是对明确限定的定义、代数或编辑性保全进行独立推理，不冒充新增论文实验。

## Ch66：9 个差额

1. **No issue，110–112 行**：构念、人口和固定 slice 与运行结果条件人口分开。60/80=75%、60/100=60% 的分母示例成立；比较共同样本的提醒未把条件正确率变成无条件能力。
2. **No issue，357 行**：TP/FN、FP/TN 与 TPR/FPR/precision 的条件方向一致；明确重新声明风险检测正类，避免方向挪用。
3. **No issue，416 行**：AUROC 的排序、概率校准和固定阈值资格分开。ECE 的分箱加权绝对差及隐藏切片问题符合该定义，没有从低 ECE 推出逐题正确。
4. **No issue，1237–1239 行**：HAT 的积分是对成功率坐标均匀加权，不是目标/源总体准确率之比。过原点拟合时 `2∫₀¹ ms ds=m`；十次采样、过原点约束与[原件 §4.1 的式 (2)–(4)](https://arxiv.org/html/2606.21954v1#S4.SS1)一致。正文保留拟合支持与外推风险，并拒绝从“乘二”单独推出 [0,1]，没有照抄原件该处过强范围断言。
5. **No issue，1411–1422 行**：有限标签上的负 log-probability、真标签校准分数、分位阈值和集合成员条件相互一致。Coverage 是集合含真标签的比例，不是 top-1 accuracy。任务缓冲只重新评分/求阈值、不回流训练，符合[原件 §3 与 §6](https://arxiv.org/html/2604.23987v1#S3)；紧随段落继续限定 exchangeability 与开放生成外推。
6. **No issue，2820–2826 行；另有 Optional O1**：两通道的 reset 抹去初始环境差异，而目标始终 continue；日志无 reset 路径概率随 horizon 指数降低，解释了信息下界，不局限于某个重要性估计器。[原件 §2 式 (2.1)–(2.4)](https://arxiv.org/html/2609.19135v1#S2)给出 noisy terminal reward 与稀少路径，和新增机制一致。下界没有被写成所有 OPE 不可用。
7. **No issue，3932–3942 行**：独立成败的 coverage `1-(1-p)^k` 与完全同步成败的 `p` 都正确；已得集合只增不删时事件覆盖单调，但 selector 可变差。错误成为众数不要求样本依赖；题间难度混合与同题采样依赖已分开。标题不再把相关性写成提高覆盖的原因。
8. **No issue，5134–5158 行**：两个可完全并行操作的乐观下界取 max、强制串行才取 sum；no-overlap 条件下的 20 ms 不能否决允许 overlap 的 15 ms 目标。明确不是实测或可实现性能保证，后文真机与 tail-SLO 路径保留。
9. **No issue，7150–7156 行**：预算内交付的已知失败，与声明继续政策下尚未观察到的终局事件分账；新前置段明确限制后段删失评分的目标，不允许借删失删除 fixed-budget 失败。风险自适应中止不自动满足非信息删失，限制正确。

## Ch72：5 个差额

1. **No issue，380–388 行**：字段规则仅保留为用途、收件方和披露许可已限定后的简化基线；未把单主体或固定收件方当成许可充分条件。本轮核的是推理收窄，不重新认证该节全部隐私文献或法律结论。
2. **No issue，743–745 行**：先分离 sharding 的放置目标与保密假设；同 epoch 乘积 `W₁TₜTₜ⁻¹W₂=W₁W₂`，跨 epoch 留下桥接 `TₜTₜ'⁻¹`，方向正确。“一般不相消”不是“永不可恢复”；正文明确线性接口条件、非线性/残差/精度问题和非保密证明边界。
3. **No issue，1462–1466 行**：DP 定义补齐任意相邻数据集和任意可测事件的全称量词；在对称邻接关系下遍历 D、D' 已包括交换方向，不需另写一条反向不等式。
4. **No issue，2581–2583 行**：数据格式排除对象反序列化直接执行代码的接口风险，不被泛化为解析器/runtime 安全或权重行为可信。后续权重编辑与独立行为验收边界保留。
5. **No issue，4480 行**：“会持续探索”收窄为“可能”，没有由单一失效场景推成所有 Agent 的必然行为；独立终止与监测义务不变。

## Ch81：3 处编辑

- **No issue，1006 行**：保留 logical trace、tool invocation、synthesized rule、derived fact 和 exact-v1 证据限制；新增“可复算而非纠错”的解释与原义一致，输入/规则无法固定时的原始证据及人工路径具体化，没有新增实证。
- **No issue，1009 行**：candidate、dependency/version、test oracle、semantic verification 和 human escalation 均保留。可应用只等文本落地，rollback 明确只覆盖受控代码/候选状态、不倒撤外部副作用；不把测试通过当所有语义等价或供应链保证。
- **No issue，1177–1180 行**：“它”改成 Evaluator-driven search，正确回指该节被 evaluator 约束的 artifact population，而非前一段报告查询或模型权重自改。

## Ch82：追加的 2 hunks

- **No issue，443–447 行；另有 Optional O2**：随机成本仍可有可信逐次硬上限；总次数受限时，逐路径总成本不超过各上限之和，不要求成本独立。该硬准入与仅承诺期望预算分开，runtime accounting、中止和质量非最优边界保留。
- **No issue，1397–1414 行**：独立既非所有聚合获益的必要条件，也非正确的单独充分条件。反例即可说明：相关但非完全相同的无偏误差仍可能由平均降低方差；独立但同向偏置或单体正确率低于半数的投票也可稳定给错。正文没有把这些独立推理写成论文实测，后续共同偏差、verifier 与 best-single 比较保留。

## Optional 与最终窄读回

- **O1，Ch66:2824**：“初始转移决定最终回报”宜精确成影响终局回报分布/期望。原件的终局 Y 在两条 lane 上分别有 1/4、3/4 的成功概率，不是 deterministic reward。现有段落后半使用“价值”，故不作为 Required；已报 root。
- **O2，Ch82:444**：“高概率界还需要逐次成本上界等统计前提”可明确为相应尾部/矩条件及依赖结构假设，并将逐次上界作为例子；无界但受控尾部的成本也可有高概率界。“等”当前可按举例理解，故不作为 Required；已报 root。

初读 Books SHA-256：

```text
Ch66 92ac033184ef47b841cb2fa2677d8f919a0b5942c3105c5398901c0cbdbe3fd4
Ch72 80fd97ab8775e7cfaeebc82b2b0922b26efe84d68631ddd733cd5a425870825b
Ch81 66a6462f72b690dcd43799f30ae0c46244c7a2fd7c159088423688c153b45a59
Ch82 0e52ee969093c8363ccad8ba0ee46d95a44b154ab11e9747f2cbe1d081659621
```

已实际完整读回本收据。`git diff --no-index --check /dev/null tasks/.books-refine-checkpoints/astra-second-opinion-i.md` 无空白错误诊断（新增文件比较返回差异状态 1，不作为语义验收）。

root 保存两项 Optional 后，本 reader 仅重新读取 Ch66:2822–2826 与 Ch82:443–447：

- Ch66 已为“让初始转移影响终局回报分布”；no-reset 稀少信息与期望价值说明仍在，O1 关闭，No issue。
- Ch82 已为“高概率界还需相应的尾部或矩条件及依赖结构假设，逐次成本硬上界只是其中一种可用条件”；随后有限次数的最坏情况准入及 runtime accounting 均保留，O2 关闭，No issue。

上述 SHA 为 Optional 修订前的初读身份，不冒充 Ch66/Ch82 的最终全文件校验值。最终结论保持 Required = 0；未重新扩大到全章、全书或全量来源。
