# 2611.18453v1 — Ensemble-of-Ensembles UQ

Black-Box Uncertainty Quantification for Large Language Models via Ensemble-of-Ensembles；exact https://arxiv.org/html/2611.18453v1 / RAW_html_18453.gz，Mon16资格既有。2+2+2=6：单prompt一致性或paraphrase混样不分同条件采样噪声→nested covariance与finite-M内噪泄入外mean纠偏→重审来源声明/预算分配，不把AU/EU名字当Bayesian真值。actual§3–4完整定义/statement、5.1–5.5及T1–7主反侧，A1.1完整proof/B校准与配对/统计开头/D至D1必要/H完整/I完整；未A2/A3全proof/C诊断表/F/E长文pipeline或图像素/代码/复现。一般shortform语言评价采用，科学/临床应用不采用。

固定modelweights：outer Gaussianembeddingnoise snap到cachedparaphrase，inner同temperature随机decode，outputembedding总cov=E条件cov+条件mean之cov。二者是所选perturbation/encoder/temperature人口的within-vbetween，不直接Bayesian参数posterior或真实无法约化噪声。Pool perinput K500而“每dataset once”只说预制批次，不是一份pool覆盖未知新query；online新input仍需要其paraphrases。snapping有重复不破iid有放回定义，但有效覆盖/语义支持另核。rawparaphrase审查约40%不严格equivalent是I自报，未独核F审计样本；proxy变题可抬between。e L2normalize/H默认MiniLM384，近embedding不认证真值/数值冲突。

**A1.1实际完整核**：outeriid、conditionalinneriid且跨outer独立，finite2ndmoments/N≥2/M≥2，unbiasedsamplecov内估计UA；Cov(innermean)=UE+UA/M，所以samplecov(innermeans)−UAhat/M无偏于perturbation UE。有限估计可indefinite/trace负，不把其无偏当每样本PSD或可靠概率，若另clip/投影就改无偏性；文Alg没有强制PSD。精确biasidentity是成熟全cov应用但此nested黑盒consumer的泄漏/纠偏接口有实际意义。全部finite-M纠偏不等零真实知识误差。

Bridge主statement要求conditionalmean局部线性、局部Gaussianposterior/coverage等额外条件；outputGaussian测试不认证不可见参数posterior，C未足核/不采用“可由黑盒保证Bayesian近似”的强句。A3/A2没全proof不授完整bounds；固定prompt重复在确定性下的**样本dispersion**为零但语义错误可同样一致；不采用任意function固定prompt必输出0的字面全称/所有hallucination都perturbpositive，邻域共错I也承认不能测出。不为这一非采用主张展开全posteriorproof。

模型LLaMA3 8/70B/Qwen2.5 7/72B，headline400decode(20×20) vsbaselines10sample，部分whitebox额外logits权限，不能叫同费优越；standardA10040GB/Python/torch，precision与完整wall未在所读必要设置明确不补。T1EU常近chance/.50，不照最高.949一cell授通用知识探测。标正确cos>.8/ROUGEL>.5均semanticproxy，共享encoder易几何偏差；TriviaEM matched400question另人口。B10/25/100 nested5×2/5×5/10×10与其他samegenerationcount，pool成本未齐；各AU/SPUQ/fixedprompt差≤.04且CI交叉，**不是等效非劣**。perturbonlyB≥25换扩pool，下降不能纯归M1。

T3 paired1000AmbigQA goldclarify/NQgoldpassage只question扰动；AUROCcontrast是错误排序改善，不是uncertaintymagnitude减小。T4clarify AU−.013不显著、EU−.218下降；evidence AU−.610/EU−.604都降，不能一一病因映射或自动问clarify-vretrieve路由。Gold干预改变标签/答案支持人口，不是部署现有真实知识独立诊断，bootstrap/Wald相关结构不代直接latentsourcegroundtruth。T5 rawAU-EU相关.647→corrected.115(M3)而M30 .283→.213只有限identity一致性，不保证真实AU/EU独立，ρ低亦不是来源语义证明。

D共享outer10 vs100decodes不是samebudget。2×2factorial twolevelROUGE的AUROC有5/8cell更好，embedding降低两个head相关不保证两真实来源分离；T15TruthfulECE各<.011受基率主导。B统一70/30evaluation/calibrationfold，单featurelogistic/15bins，rawuncertainty非prob，低ECE是拟合后的errorprob且不同correctlabel，不能直接叫rawcov校准。LongformT6仅50NQquery/claims1104或872，有querycluster，pipeline/E未独核不采用全longform能力；mainavgEntail更高AUROC与若干baseline低ECE保。

纠偏单matrixsubtract不免outerN*innerM/500paraphrase生成、embedding/全cov、poolNN/选择语义审计、calibrator与完整judge成本。Adaptive25decode仅报告/未F全核，不授服务wall优势。Books具体owner待核，不预I/NC/Only。
## Ch66具体差额/窄PRE

实际Ch66 431–460完整正确性sensor/MUSE与评分/摘要/LMSpell/读出交接，1470–1484完整sample-vposteriorvariance接口。已有不能由ensemble分歧认知来源，但未承载同prompt条件内部有限M采样噪声进入outermean covariance的exact泄漏及nestedconsumer纠偏。只此精确统计接口深入，不把Bayesianbridge/来源语义授权塞进Books。拟MUSE完整段后/更细judge分值前一段+note。

> 输入改写与同输入下的随机生成还可以分两层采样，而不把所有答案混成一份分歧：外层取改写条件，内层在同条件生成M份输出。即使两层独立且有有限二阶矩，内层均值本身仍有采样噪声；因此外层均值的协方差等于条件均值的真实协方差，加上平均条件协方差的1/M。[一条黑盒嵌套估计分支](https://arxiv.org/html/2611.18453v1#S3)用无偏样本协方差估两项并减去这份泄漏，前提是N、M至少为2、外层iid及内层条件iid/跨组独立；有限估计可非半正定，额外clip后也不能继续照签原无偏性。这纠正的是给定改写分布、encoder与温度的统计量，不是把两项自动识别成真实aleatoric/epistemic来源，更不能仅凭较低head相关决定问澄清还是检索。应保存改写语义支持、两层预算、解码/encoder与聚合和独立错误标签，分别验误差排序、校准与完整成本；预制改写、全部N×M生成及语义检查仍付费。预算小、改写变题或消费效果不合时，保单prompt/较少已验采样、可信任务verifier与Unknown，不由协方差无偏或较小ECE批准逐题真值、Bayesian保证和免费可靠性。<!-- source-family:SF-2026-ARXIV-2611-18453 -->

本人note拟：`SF-2026-ARXIV-2611-18453` — Daily2026-11-17；exactv1§3–4/5.1–5.5/A1.1完整proof/B/D/H/I必要，2+2+2=6，仅finite-M内噪泄入outermean协方差/统计target差额深入。保perturbation非Bayesian、条件iid/二阶矩/PSD-v无偏、matchedB与pool费用、raw分-vAUROC/ECE与基率、质量反侧，不签A2/A3/C/全posteriorproof或实现复现。PRE/SAVE/POST依真实后到层，不预I。
