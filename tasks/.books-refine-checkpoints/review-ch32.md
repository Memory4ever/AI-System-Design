# Ch32 第二轮独立语义复核：完成

## 上下文与真实范围

- Owner：`TRAIN-PPO`，正文仅写 `books/part-04-training-system/32-ppo.md`。
- 重新完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE 与 LEARNING_STATE 顶部 Books 授权，独立建立本章的 reward→return/value→advantage→behavior ratio→clipped update 论证，不套用前章审阅结论。
- 连续实际读完修改前1–692行全部机制正文；693为真正Review notes。修改后为1–694，695起Review notes。没有依赖标题清单、脚本或旧review/作者收据作语义验收。
- 必要邻接正文：Ch31 1870–1915的owner/收束/下一章交接，Ch33 1–40的group-relative estimator入口；未审别章结论。

## 具体问题与最小修补

1. 基础policy-gradient式未声明未折扣目标，后文却引入一般γ的return/GAE，容易把目标折扣、估计折扣和采样时间权重混用。补明基础式先取有限回答γ=1；若目标为`E[Σ gamma^(t−1) r_t]`，整轨迹梯度中的对应时间权重或折扣state测度必须匹配；将γ仅用作估计偏差–方差旋钮时应另作说明。保留原score-function公式、baseline证明和GAE递推。
2. Critic稳定性段原把reward区间直接当value区间；对逐token reward、KL shaping或不同discount/horizon未必成立。改为已知return target范围；单终奖、γ=1、无其他shaping时可直接沿用outcome范围，否则重建目标界。后续bounded-head条件同步改为return target范围。没有把所有return范围限制强行套成同一recipe。

定点primary：[GAE原文v6 §2–3](https://arxiv.org/pdf/1506.02438v6)明确区分未折扣任务目标、作为估计参数的γ与γ-just性质；只核本次定义边界，不审全章旧论文。官方Spinning Up PG页面本次返回429，未作为成功读取的证据。第二项直接由本章return定义与终奖条件推出，不宣新增论文结论。

独立小算例核查：两步、首步reward0，末步Bernoulli成功概率由一个logit控制，γ=.5、p=.5时，折扣目标的有限差分梯度为`.12499999999665555`，带时间权重解析值`.125`，误用未加权末步score项则为`.25`；两个即时reward各1时未折扣return可为2，故即时reward范围[0,1]不能直接当一般value范围。这是定义检查，不是训练benchmark。

## 其余正文判断

原样保留PPO正负优势clipping例子与纠偏反侧、old/ref区别、GAE终止/截断、loss符号与mask、训练迭代及四模型费用。后续按目标/优势producer/行为概率/更新约束分组，正文区分实测和推导、代理value与真实outcome、prefix/trajectory占用、条件density与marginal、图内credit与因果credit、硬投影与clipped surrogate、环境span与policy动作。各机制的费用、旧分支与失败边界没有移去notes或删掉。

没有发现必须另改原论文公式、实验数字、版本事实或章节结构的具体问题；不是对全部历史论文proof或实现的重新认证。Ch31交付reward/reference合同，Ch32展开一次可核更新，Ch33接group baseline；本章交接自然，不替reward correctness担保。

## 保存、实际读回与保全

- 写前全章快照：`/private/tmp/ch32-review-ZylrPb/32-before.md`；SHA `227e98fa9e2e88fbd1f4ed03049deb42fb26604a5aafb51b0b973eeed8cd00dd`。
- 最终SHA：`27f3cb476061c4be63504a273cb12daf2ad4217376d3497dfef54cc933618963`；865→867行。
- 完整两处diff已实际阅读；第一处读回35–102，第二处先读410–443、最终措辞后再读410–432，覆盖定义、公式与双侧论证。
- 整个Review notes逐字节不变；完整差额仅上述两处定义修补。原非空行仅4行替为5行，其余全部保留；实际diff确认没有借multiset掩盖重排。
- 全章94个HTML/source marker与112个URL的multiset完全相同，44个fence不变；全部本地Markdown目标检查无缺失。没有新增正文链接或删除来源。
- 目标章working/cached `git diff --check`通过，收据空白/结束换行另核。既有MM状态保留，无stage/commit/push，无共享State/todo/plan或其他章写入，无Research或子agent。

本章全部机制正文独立复核与两项窄修完成；写位释放，等待parent分配。不授全书或原论文复现通过。
