# 2606.26772v1：公开 hypernetwork 与私有数据摘要

root（非 Report 作者），2026-11-06。沿用 R107–109 准入与正常日门，评分7，完成与拟采用命题匹配的深入必要审阅。精确 [v1 HTML](https://arxiv.org/html/2606.26772v1) 实际 HTTP200，原件为 [`ROOT_BODY_2606.26772v1_20261106.html`](https://arxiv.org/html/2606.26772v1)。实际读 §2.1、§3–4、§5–6；因隐私保证、预算和 public/private 支持直接相关，定点补 Appendix A 的 Corollary3 证明、Appendix E 计算/基线/模型设置及 Appendix F 分布变化实验。没复现代码，未全读复杂误差证明或所有图。

## 机制及证明权限

不对私有数据反复迭代带噪梯度，而先用**独立公开的任务数据集**训练 dataset→parameter hypernetwork。部署对 N 个私有点各做固定 encoder、L2 clip，平均后只加一次 Gaussian noise，固定 decoder 从这份摘要输出参数；本文实际生成的是冻结 diffusion base 的 LoRA，不是重训所有 base weights。公开训练阶段仍加入对应噪声以匹配部署，不能说公开预训练免费。

§2.1/Appendix A 的相邻关系为固定N中的单记录替换：clipped均值L2敏感度≤2C/N；Gaussian机制给摘要DP，固定且不依赖私有数据的 decoder 由 post-processing 继承保证。Corollary3 的明文条件是 ε、δ∈(0,1)，噪声方差至少 `8 C² log(1.25/δ)/(ε² N²)`。这条证明不覆盖所有实验ε，更不证明“任意公开/私有混用也私密”。同一个已DP摘要的后处理不同于重读私有数据、重采新摘要、选择clip/encoder、私有评估/调参；后者仍须明确邻接单位与额外隐私核算。记录级DP也不是用户级DP。

§4理论是合成线性回归：球面输入、Gaussian观测噪声、参数坐标重要性按指数γ>1/2衰减；upper bound假设特定受限MLP类的经验最优解和足量公开任务，带公开泛化、有限样本、DP噪声、低维截断项。下界针对零初始化、full-batch、指定clipping/LR/noise与样本条件的DP-SGD。可采用“摘要维度与压缩偏差/噪声有取舍”，不能称对任意DP-SGD/模型的普遍支配、实际SGD一定找到理论最优或所有LLM训练免噪声。

## 关键评价与反侧

ImageNet64 unconditional diffusion checkpoint；CIFAR10共60000图一分为二，30000 public构成30000个kNN任务，每任务128点，另半用于100个私有kNN任务。CLIP512维输入，128维dataset embedding、Transformer4层、40,704个rank1 attention LoRA参数，318×128 query tokens；每私有模型生成1024图，与对应128私有图算FID，汇总100任务均值/SD。固定δ=1e-5；结果只支持这份小数据/任务结构的作者对照，不是语言模型、自然不同用户分布或真实匿名性保证。

Appendix E：hypernetwork公开训练200epochs、batch4；8×A100 40GB，未披露dtype/服务并发/线上SLO。DP-SGD等基线在100/400步与两LR中取较好FID；用于预选LR/clip的非私有3000步实验用了100私有任务中的8个，**该实验选参不是被基本Corollary自动覆盖的DP发布流程**。同样，全体私有FID/模型挑选若释放也要另计；本文机制级保证不自动变成全评估流水线的隐私证书。大量public训练、编码/摘要与LoRA注入、所有弃选运行/生成/私有评估均是成本，不从FID推出端到端廉价。

Appendix F把public换ImageNet64时仍测private CIFAR10小任务，但任务量变128万、模型规模/clip/训练配置也改；支持存在一个受限迁移实验，不是公共/私有分布任意错配的鲁棒保证。主实验 ε≥1 的图不能仅凭写明ε∈(0,1)的简单Gaussian证书授同强度保证；若采用具体ε≥1数值，须补该噪声标定/会计原件。当前不等待可选代码：只保留定理明文范围内的机制，以及明确标作作者实测的受限效用，不把未闭预算环节授予隐私或安全保证。

## Books 判断交接

首次必要与证据边界已完成。可承载的长期命题是**把私有信息瓶颈放在一次有界摘要，再由独立public-trained decoder后处理；它与逐步私有梯度更新是不同预算/支持合同**。请 sole writer 对照现有 privacy/training 唯一owner，已有具体覆盖就NC；如真实缺此分支，只针对这个机制及其限制整合，不补全论文所有公式或包装全pipeline DP。root负责本项实际owner/采用核回，其余reader不重复Methods；尚未据此宣称Books落实。

## 实际 owner 判断：具体已有覆盖

root实际读Ch72的private fine-tuning/runtime/usage-insights分层与post-processing正文、固定base/私有adaptation保护对象、资产选择/重复发布会计组，以及“一次sanitized release可以供后续学习复用”到目标改变/方差/重复使用同release的完整论证。`PLATFORM-SECURITY`已经承载**先经有界DP发布，再让独立非私有consumer学习或解释；后处理不免除原始私有访问/选择与新发布会计，也不保证效用**。26772可支持的长期预算分责属于具体已有覆盖，而生成LoRA的public hypernetwork、特定线性有效维度界和小数据FID是这一分支的局部实现/证据，保Report，不称现书已经实现该decoder或证明其所有epsilon。无需因7分必须新增段落，也不从Cor3补写全实验DP证书。

NC已具名完成而非仅主题匹配，无Books新写；待writer实际Report采用后root一次核回。此判断不删准入候选、不降原7分、不跳过深入必要审阅。

实际采用核回：root已完整读回真实SAVE的26772候选行及独立§4，原7/深入完成/Jun26、Cor3范围、private选参与重复发布会计、特定理论与效用、完整成本均保留；具体NC与实际owner一致，不授全pipelineDP或任意epsilon。实际采用通过，不新增Books，不授整日验收。
