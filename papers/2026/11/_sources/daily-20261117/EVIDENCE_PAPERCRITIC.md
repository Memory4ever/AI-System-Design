# 2611.17834v1 — standard necessary

PaperCritic: Training AI Reviewers to Assess the Soundness of Papers，exact https://arxiv.org/html/2611.17834v1 / RAW_html_17834.gz，Mon16已核。2+2+2=6：humanreview模仿/整体偏好/相似度混评价目标→reviewpoint sound×substantive precision与已知reference unique coverage recall分估、reviewlevelF1 GRPO对照→学习目标应同时约束支持性与覆盖而不是像原review/多提问题。非新领域AI工具组合/单bench排行准入。

实际§3–7/Limitations与C/D1/E/F必要；未A全annotation协议/I递归方法/G风格样例/Jprompt，不展开Nature科学或医疗/生物任务操作，也不采各OOD领域质量结论。只有一般评审训练目标与评价条件，无源码运行或复现。

Soundscore2才sound，linkage>=2且severity>=2才substantive，Q乘binary；precision按生成点逐个评而非是否reference匹配；recall对已知高质量reference many-to-many但每ref最多一次，不匹配新concern不等wrong。提取3–6mainclaim/每1–4evidence，经route选claim再估substantive，可能漏真实claim与外部证据；含externalcitation的point剔，非文献查全/novelty/acceptreject。989paper889train100test，23215points人62.4%+GPT5.2synthetic37.6，GPT5.4qualitylabels；仅7paper226point/3experts的SpearmanH-M .624 vsH-H .597不授global客观真值或所有paper标签无错。

SFT最高9point按claim交错，RL完整reviewlevelharmonicF1、GRPO/DAPO tokennormalization/batchrewardSD/KL.003，各step5paper×6rollout，不等pointwise奖励。distilledQwen3-4B soundRM/GPT5.4teacher，同GPT5.4自动主grader可有评估偏置；Qwen3.6-35Bsubstantive+matcher，50trainheldout选/839paper混16,288trainexamples，soundPearson .407是与teacher相关不是truefactualacc。低RM变弱丢precision27pp/recall17.8体现代理质量条件，不授某RM全域更可靠。

samebase4B/SFTinit/RL各reward同hyperparam支持有限目标对照；preference比较未qualityfilter人review、ROUGELsum按highqualityrefs不同口径；DPO5238pair/873paper、等pointlen与3pair/epoch只对应6rollout数，不是等全生成/评分算力。表6noMatcherprecision65但recall10.3/F113.2，noSoundprecision13.1/recall53.0，noSubstantiveF136.1、matchingprecisionF125.7；支持两轴有限取舍而非每项成熟原理新发明。8B F134.9<4B45.1保，不能从同familylarger普遍优/小模型必胜。

C全参数BF16/FSDP/activationcheckpoint/AdamW、seed42，SFT3epoch/max16,384total，DPO/RL2epoch/16,384prompt+2304completion，policy5A10080+reward3A100，DPO4卡不同。D1trainedinputcap14336/prefix/4paper截断；frontier/basefullinput又附最多8point及100wordtarget/132wordmax，长度目标按PaperCritic输出统计定。parsertrained可paragraphfallback/保重复，另lengthsuite严格format+duplicate+reasoncheck/最多2repair重试；不是所有同prompt/samecontext/samecallbudget。全responsePaperCritic1392vsSFT620tokens、first8 retained1242vs544，retokenQwen计长非billed/hiddenreason费。

100testpaper一次run，macroF1不是macroP/R再harmonic；F100k pairedpaperbootstrap只testsamplesampling，未seed/annotationuncertainty/多重调整。vsDeepSeek+5.82ppCI[-.75,12.62]跨0不授确胜/等效；Opus+6.03[.32,11.82]条件有限。另一Gemini3.8grader对三models趋势一致非所有独立人真值/全baselines。human7expert各1paper、5/7偏好/19/35top5探索且相关点非35独立审稿者。只knownrefs coverage非complete，48%等precision本身不足无人监督。

所有OCR/PDFtext/claim抽取/quality标注teacher、RM蒸馏/候选选择、SFT/RLrollout/各point评分及matcher、隐藏reasoning/repairretry和独立人核成本均须计入，未给完整训练wall/生产SLO/全安全验证。OOD仅读主汇总表不采用Nature应用质量或code/legal自动审签，模型仅辅助concerns不替独立论文事实和人类验收。Books待具体对照。

Books实际Ch31多目标聚合370起完整SoftMin/硬门/binary乘子与示范verifier三段、SER/ESR交接已读，现有“聚合不能签hardconstraint”与“示范相似不签正确”不承载逐生成点独立quality分母-v已知reference去重coverage分母的具体consumer接口。Ch66toolrecall-vanswer链仅复查局部，非本次训练目标owner；不因通用多目标/F1本身造gap，差额在reference命中与真实性分责。唯一 `TRAIN-RLHF`，拟“这种分支提高bottleneck adherence…”完整段后/“辅助判据也可以乘…”前单段，仅接口深入不搬论文任务配置或完整训练配方。

逐字PRE：

> 多目标还可能拥有不同的分母，不能先把它们都改写成“像参考答案”。当输出是一组可独立核验的批评或检查项时，可以逐生成项检查其前提是否受输入支持、是否实质影响目标主张；另以去重后的已知参考问题集测覆盖，每个参考即使被多项命中也只计一次，再把两轴聚合为训练奖励。[一项受限评审训练](https://arxiv.org/html/2611.17834v1#S5)据此把“正确而有用的生成项比例”与“已知问题覆盖率”分开：未命中参考的新问题不自动错误，只提高参考相似度也不授前提正确。去掉任一评分/匹配环节的反侧支持该人口下的取舍，不证明F1或共享judge是真实质量的充分条件；提取的主张、reference缺失和判分器误差仍进入奖励。所有标注/抽取、评分器训练、逐项判断/匹配、policy rollout及独立事实核验均付费；参考、判分或真实结果支持不足时，保留分项报告、可信人工/确定性检查与原policy，不由较高aggregate或模仿人类review批准完整覆盖、接受决定和安全。<!-- source-family:SF-2026-ARXIV-2611-17834 -->

本人note拟：`SF-2026-ARXIV-2611-17834` — Daily2026-11-17窗Nov16，exactv1§3–7/Limitations/C/D1/E/F必要，2+2+2=6；仅逐生成点quality与去重已知referencecoverage不同分母差额深入，不称F1通用创新。保samejudge代理/低RM反侧、prompt/parser/预算差、单run与DS pairedCI跨0、8B反退/全费，不采Nature科学领域质量或自动审签。未核源码/复现；PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。
