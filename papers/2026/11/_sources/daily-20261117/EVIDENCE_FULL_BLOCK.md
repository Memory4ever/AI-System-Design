# 2611.17754v1 — standard necessary

See Every Block Once: Variance-Reduced Post-Training for Masked Diffusion Language Models，exact https://arxiv.org/html/2611.17754v1 / RAW_html_17754.gz；Mon16已核。2+2+2=6：blocksurrogate每次iid抽block会漏块且重复→同K=C分层各block一次保同surrogate无偏且去betweenblock variance→重新考虑MDLM后训练采样设计，不以简单全块模块/均分提分入。

实际§2–7完整必要/主表1–2、A1–2、C3、D1定义、H1–3关键反证；未全其余附录/证明/实现/复现。普通分块ELBO并非生成精确likelihood：当前block部分mask且未来全mask，ℓ在整个extended mask S_b上sum、按γ=|S|/L归一，不仅当前blockmaskedtokenloss；t→floor后min1不是连续Bernoulli原ELBO逐字同式。Full保持他们定义的uniformb/t/subset surrogate；“无偏”不授真实logprob/真实RLgradient/非线性clippedratio无偏。

K=C时每block独立t/subset，各blockmeanμ与withinσ有限、independence下Fullvariance=within/C，Rand=(within+between)/C；若between0仅等，不保证严格低。主式K/C比只对该FullC-vRandK不能泛任意K；D1另定义K=qC+r，每blockq次、剩r无放回，K<C不能“每块都看”，不将同一式机械延伸。C3理想onpolicy去clip+adv未标准化；实际A1 μ4clipε.5/β0，有更新重用，理想线性surrogate论证不授全部offpolicy训练方差保证。

LLaDA8BInstruct/QLoRA NF4/bf16，rank128(code64)、两A6000或6000Ada/PyTorchAccelerateZeRO2；seed42单训练seed。所有方法同4ksteps/AdamWlr1.5e-6/microbatch与gradaccum，主K=C4/L256B64(code512B128)/diffstepL2，每步共4(mask)估计；same samples不等全部E2E费相同，无训练时延/peakmemory/SLO数据。GRPOgenerations4(code2)/μ4、reward与任务格式/校验仍费；主full-vRand确实同surrogate隔离采样，而SPGsandwichobjective另变，不能都归估计器。

T1Full-vRand五benchmark均改善/均值+12.79pp是等权异质指标，CountdownFull66.41<SPG70.31，非全baseline胜；seed单次无CI不称普遍稳定。A2 Sudoku明确pooled empty-cell accuracy非完整puzzle solve，91.39不能叫成功解91.39%题；HumanEval164greedy singlePass1、数学answer规范化/容差。A1 MATH训练ankner/math-500与evalMATH500名称重叠且未披露独立split隔离，不采用该项heldoutgeneralization；Countdown同dataset命名也不补未核split/去重。此限制不推翻采样理论/同人口局部对照，不为此读全训练代码。

§7初base1000训练prompts每个一response/MC1024作近似reference，不是真loglikelihood；K4Full Spearman.878/RMSE50.1 vsRand.602/136，近RandK32只objectiveestimate精度，不是8x训练加速/质量同等walltime。50t/subset plug-in计算perprompt variance比再平均.076–.122，不是所有populationvarianceglobalratio。H2用Full训练各1k/2k/3k/4kcheckpoint、100evalprompts/g4/S50、dropoutoff，去allrewardequal的zerogradprompts，adv固定未归一、β0；gradientratio.79–.96远非loss.10–.16。未隔离每步全块signalcoverage与variance哪项导致质量，作者明确不授唯一variance因果；只Fulltrajectorycheckpoint的梯度诊断不等整个Rand训练人口或完整优化noise。

§6K2/6/8/C8扩展只其主文摘要支撑方向，不采用未独读附录的逐项数值/全域；高K效应缩小，无通用最优块数与importanceweighted方案实现证明。全部rollout/decode/reforoldforward、K估计/反传/adapter、数据校验/组reward、sweep与独立最终测试付费；单格式论文结果不授生产并发/尾延迟或任意MDLM改善。Books待具体owner；采样分层是成熟原理复用，新贡献限该MDLM surrogate consumer及关键反证，不搬一般统计教科书。

Books实际Ch33 944–1003完整diffusioncredit链、AGRPO时间分层/SPG/GDPO/后续gap与互补mask段均读，Ch24生成owner相邻497–527亦读。现书AGRPO是已保存填充轨迹上的step有限和、GDPO是固定求积带偏差；未有uniform blocksurrogate的equalallocation保持原期望/去betweenblock项及loss-v实际gradient区分。唯一`TRAIN-GRPO`，拟GDPO完整段/2510-08554 marker后、Signed bound值关系段前单段，只加此估计接口不重写生成范式。

逐字PRE：

> 若外层不是连续时间而是有限个等权block，也可以不改成带求积偏差的节点近似：在每个block内仍独立抽时间与mask，只将有限预算从有放回抽block改为每块一次。[受限full-block对照](https://arxiv.org/html/2611.17754v1#S3)在样本数等于block数、各层独立且方差有限时，保持原block-surrogate期望并去掉block均值差造成的抽样方差；它没有消除层内mask噪声，更没有把surrogate变成精确生成概率或真实终奖梯度。预算不足时不可能每块都看，余数配额、mask可见性与loss权重须另行声明。估计值更稳也不等optimizer噪声同比下降：原局部测量的梯度方差降幅远小于loss估计降幅，每步覆盖所有block与最终质量收益亦未拆成唯一因果。Rollout、全部block求值/反传、奖励、选参与独立任务回归仍付费，相同MC项数不是端到端同费。应保存block/未来mask域、各层次数与独立性、old/current条件和实际裁剪/复用规则；目标、数据隔离或净收益未闭时，保原随机估计、较多独立mask与已验终奖更新，不由有限和无偏或单seed均分批准通用稳定、持出泛化和净加速。<!-- source-family:SF-2026-ARXIV-2611-17754 -->

本人note拟：`SF-2026-ARXIV-2611-17754` — Daily2026-11-17窗Nov16，exactv1§2–7/A1–2/C3/D1/H1–3必要，2+2+2=6；仅uniform block层的同预算分配与surrogate-v梯度验收差额深入。保单seed/gradient .79–.96而非loss .10、MATH数据隔离未披露/Sudoku空cell/非全费匹配，不授精确likelihood/一般offpolicy无偏或净速；未核实现复现。PRE/SAVE/fullselfread/same soleactualPOST仅后到真实层。
