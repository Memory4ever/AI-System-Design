# Jul14 Books 逐字 PRE 提案（尚未写入 Books）

作者：`/root/jul14_supp_author_nov13`。必须同一 sole reader 确认必要证据和完整前后肩，再由 root 协调窄位；本文不是实际写入或 POST。

## A. WORLDVIEW-REPRESENTATION / Ch5

位置：`books/part-01-worldview/05-what-neural-networks-learn.md`，完整前肩是以“`h_l` 不是对输入的中立描述”开头至“即使人类认为它无关紧要。”的段落；完整后肩是“Representation learning 的关键收益”整段。仅在两段之间插入以下一段；不改变两肩。

> 预测目标有时还要求表示保留类内差异，而不只是把同类样本压到一个点。先将隐状态总方差按同一采样人口分成同token的context变化、同category内token身份差异与category之间的差异，才知道所谓“尚未坍塌”测的是哪一项。[一个语言模型受限分析](https://arxiv.org/html/2607.09487v1#S3.SS4)给出二元category的具体下界：令q(h)是类别内两token之一在隐状态h下的模型条件概率，qbar=E[q(h)]，总类内dispersion D=E||h−Eh||²，期望均取该category的条件context人口；若q由线性读出经sigmoid形成，且读出差向量范数不超过R，则 `D≥16*qbar*(1-qbar)*I/R²`，I=E[KL(q(h)||qbar)]以nats计。因此，仍需随context改变的token选择不能一边保留有界读出、一边把相应类内状态全压平。这个界不定位哪一语义方向存信息；token-identity分量与I的关系仍是有限模型的经验结果，多类推广也只是猜想。中心化几何与无量纲方差口径须先核，漂亮simplex或低方差本身不证明语义完整或允许压缩。全部activation采样、分解、读出估计与独立任务回归均计费；模型、类别、语料或读出条件不合时保原状态与直接输出验收，不由该下界批准通用架构或无损剪枝。<!-- source-family:SF-2026-ARXIV-2607-09487 -->

本人note窄位：该章 `## Review notes` 后仅追加一条新family note，不改已有note：

- `SF-2026-ARXIV-2607-09487` — Daily2026-07-14补Jul13BJT，3+1+3=7；exact-v1 §2–4/Prop4/§8与直接反侧，类内总dispersion的二元线性logistic信息floor；保位置/人口/模型自己的conditionals、理论-videntity分量归因分开、多类猜想/finite-lambda与AdamW无干预局限。未复现或核实现；实际PRE/SAVE/唯一POST仅依本日canonical后到层，不预签。

## B. MODEL-FFN / Ch16

位置：`books/part-02-model/16-feed-forward-mlp.md`，前肩“不同 activation 的数值范围、平滑性和 kernel 支持会影响训练与执行，但不能脱离具体模型声称某一种始终更好。”；后肩“非线性也可以由投影后的Gaussian响应构成”完整段。仅插入以下一段。

> 若把FFN的中间响应限制在[0,1]，再以交、差等组合形成可读的detector，训练还需区分“接近0/1”与“随输入有用地变化”。对有界通道v，恒等式 `E[v(1-v)]=mu*(1-mu)-Var(v)` 说明crispness零罚既允许跨输入在两端取值，也允许恒为0或1；它不保证输入依赖，固定mu时更不能把最小化该项叫作最小化方差。[受限125M模型对照](https://arxiv.org/html/2607.08946v1#S4)在crispness之外，从训练开始给每通道增加低于阈值才付费的variance hinge，排除死常量的共同零罚解，而不强迫所有通道具有同一平均触发率。这个修补不保证可命名的真实概念或安全编辑：选择性比例受阈值与checkpoint影响，过强floor与过高Boolean比例已有质量/晚训稳定性反侧，单seed结果也不授大模型普适性。采样统计、正则与完整训练/质量回归都付费；输入人口、梯度或质量失配时，保留成熟GELU/SiLU/gated分支，不把“crisp”或更高可读比例当作能力证书。<!-- source-family:SF-2026-ARXIV-2607-08946 -->

本人note窄位：`## Review notes` 后一条：

- `SF-2026-ARXIV-2607-08946` — Daily2026-07-14补Jul13BJT，2+1+2=5，原文§4.2方向错误与拟采缺口触发受影响域深入。exact-v1 §3.1–3.5/§4/Eq7–8/§7：只crisp-vinput-dependent区分及variance hinge，不采“variance-minimizer”误述、唯一零loss状态或通用语义/净速；保125M单seed、阈值脆弱/强floor/Boolean晚训反侧与全费。未核源码/复现；实际PRE/SAVE/唯一POST仅依本日canonical后到层，不预签。

## C. MODEL-LONG-CONTEXT / Ch22

位置：`books/part-02-model/22-long-context.md` NSA介绍段末“远程 block 时不可恢复的信息损失。”之后，后肩“原生三支路也不必在每一层同时执行”ASA整段之前；不改两肩，仅插入一段。

> 在保存全部可寻址KV的分支中，还可问每块summary丢掉了哪一阶query响应，而不只把selector当黑盒。令q已吸收attention scale，块的精确未归一mass是 `sum exp(q·k)`，读取全部keys才能算准；等长L块的log-mass二阶展开包含共同的logL、均值项 `q·mean(k)` 与协方差项 `qᵀCov(k)q/2`。[COBS的受限机制研究](https://arxiv.org/html/2607.09052v1#S5)把每块key协方差压成低秩/子空间descriptor后缓存，Decode用它估计mass；GQA先按各query head自己的总mass归一再聚合打分，随后读所选原KV，因而summary独立于未来query但评分仍能反映块内分布。该选块准则放松了value差异、忽略部分head权重与GQA非线性惩罚，不是任意输出误差的精确最优。协方差二次项恒非负，不能表达偏斜方向，高rank会误抬distractor块，作者multi-key实验反而退步；约1.2B、RULER式SFT与NoPE差异也限制对照。descriptor构建/量化、读流量、选块及真实kernel/完整任务回归都付费，较少KV读取不等端到端加速；质量、rank或净预算失配时保较低rank、更宽远程预算或dense读取，不将精确mass oracle的能力转签给近似selector。<!-- source-family:SF-2026-ARXIV-2607-09052 -->

本人note窄位：`## Review notes` 后一条：

- `SF-2026-ARXIV-2607-09052` — Daily2026-07-14补Jul13BJT，2+2+3=7；exact-v1 §3/A1–3、§4–5、§7.1–7.7/§9必要，二阶query-independent block descriptor与mass近似分责。保NSA复制非原结果、1.2B-v1.7B预算、NoPE/dense confound、RULER式SFT、rank/skew负反侧和traffic非端到端速度，未复现/核kernel。实际PRE/SAVE/唯一POST仅依本日canonical后到层，不预签。

