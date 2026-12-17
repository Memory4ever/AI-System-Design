# 2023-12-09 四项重要修订独立确版证据

复核者：主对话，非 12-09 作者及初筛。以 [真实 Replace 栏和父子对应](FOLLOWUP_3.md#replacements-第二组定点父子版) 定来源日 BJT 12-08。以下只记本窗变化，不重评原家族、不改日期；未运行实现。

| 项 | 证据和最终采用边界 |
| --- | --- |
| #466 MAUVE [v1 §4.1](https://arxiv.org/pdf/2212.14578v1#page=17) → [v2 §7.8/Fig.21](https://arxiv.org/html/2212.14578v2#S7.SS8) | v1 已拆 VQ 近似与有限样本统计两类误差及上界；v2 100 次 Monte Carlo 的新诊断只测给定分箱上的 frontier-integral 统计误差，分别固定量化支持 k、改变 n，或反向；将界乘 30 只对比斜率。图(b)图像 k=1024 的小样本时分布相关界更贴近，大样本无关界斜率更贴近；(a)/(d)均不能对应斜率。保形成 embedding、抽样、分箱、可信 reference 和重复估计开销。仅报告；Ch66 不把上界、实测斜率或分布拟合混成同一种质量证明。 |
| #500 AMPLIFY [v2](https://arxiv.org/pdf/2305.11426v2) → [v3 App. B–C/T6–9](https://arxiv.org/html/2305.11426v3#A3) | 旧机制已用小代理选诊断示例与后验词提示，不重讲。v3 新加候选数/例数及更大代理的对照；T9 GSM8K 的 answer-only 22.7%、CoT 43.5%、AMPLIFY(gpt2-small) 27.4%，说明后验诊断在多步题不能替 CoT。T8 的 gpt2-medium 对 Coin Flip OOD 59.6% 仍低于 CoT 61.0%，不能照摘要通用胜。新采样、代理筛选和提示 token 均付费；仅报告 Ch66 代理不能认证忠实解释或因果。 |
| #528 Grounded VSR [v1 输入/输出探查](https://arxiv.org/html/2308.09778v1) → [v2 T1](https://arxiv.org/html/2308.09778v2) | v2 在同一 LXMERT 的 VSR train set 明比冻结主干、训二元头 vs 端到端：ZS/random 54.0/60.0 vs 65.6/74.1，随机机会 50/50。ZS 是基准拆分，双方均微调过，不应写成零训练 VS FT；相关性图也不认证真的绑定空间对象。算力配置和通用开销未披露，不假称等预算；含训练、检测和人工核验成本。仅报告，不重收原 grounded 排名机制。 |
| #552 LVLM VQA [v1 App. C](https://arxiv.org/html/2310.06641v1) → [v2 App. C/T5–6](https://arxiv.org/html/2310.06641v2#A3) | v2 新做序列似然按长度归一。未温标的 PaLI/PaLM/GPT-3 ECE 分别 0.081→0.121、0.107→0.175、0.177→0.272；另一方面 Lens 集成选择 T6 的 logistic BEM 49.9%→50.6%，不可仅用 ECE 判选择效果，更不是所有答案正确率。温标后部分 Brier 方向也不同。保模型各自求值、标定和检索；同源指标的反侧仅报告，Ch66 已分校准/决策效用、覆盖和总预算。 |

均可用于作者更新本窗版本差额，不新增家族和 Books 写入；已登记的其它独立审阅不重复。
