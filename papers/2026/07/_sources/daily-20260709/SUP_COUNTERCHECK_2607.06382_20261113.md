# 2607.06382v1 — 固定目标与 minimax 量词检查

作者本人数学检查，非作者源码/训练复现。原件为 [exact-v1](https://arxiv.org/html/2607.06382v1)，同目录完整 SUP_EXACT_2607.06382_20261113.json；实际§3–7及补充§4–5完整读，仅中心 Theorem6/Cor8/Prop10 受影响域加深，不遍无关证明。

补充§4 G2 给的是 inf_estimator sup_{||f||H≤R′} risk(f) 的函数类最坏情形下界。G3 令 R′=||f*||H 后，直接写 inf_estimator E||fhat−f*||² ≥ positive C·δ·k*²·||f*||²/(D² n)，sup 已经消失。主文Theorem6 Step2使用同一步，补充§5 parity再次复用。

固定任意非零 f*，在 G3 显示的 pointwise inf 中，选不读取训练数据、恒输出这份固定函数的 estimator fhat(S)=f*，则对任意 n/噪声其风险恰为0。只要右端所称C、δ与范数正且n有限，它严格为正；故印出的对“所有估计器的固定目标风险”下界不能成立。该常量估计器不是可供未知目标部署的学习算法；它只暴露量词错误，不能从而宣称真实KRR在任意n都能恢复未知sawtooth。

把本来应是未知目标类上的 estimator 约束、具体KRR regularization或真实点态谱下界补回，需要新的明确命题和证明；不能由较大RKHS范数或成熟Fano名称补造。主文/附录当前没有消除该转换，smooth/parity有限实验也不能证明固定维度随L的指数样本复杂度定理。sawtooth实验明确训练失败，parity是另一domain/不同w/优化/固定λ，不把两者合成为同一理论见证的算法实现。

处置：本篇新增的中心 depth-explicit 指数样本复杂度保证暂不用于正面证据/Books；不声称所有NTK-v-feature-learning分离不存在、不否定所报有限实验、不判作者实际代码错误。重开只需精确版本中合法的目标类/估计器量词、能支持所称固定目标KRR界的证明，并把实验与该命题边界对应；不无限追无关旧版/全附录。是否整family H与其余必要层由same sole独核后确定，当前尚未终判。
