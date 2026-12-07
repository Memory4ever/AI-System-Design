# 2611.18261v1 — training-only structural support

Structural Self-Teaching for Compositional Generation in Unified Multimodal Models；exact https://arxiv.org/html/2611.18261v1 / RAW_html_18261.gz，Mon16身份既有。2+2+2=6：理解path可localize但生成missing/binding错→frozenunderstanding attention phrase-support经pool对齐和临时scaffold回训generation→结构教师/训练辅助/部署撤除分开验。实际§3–5.3/T1–7/A1–3/C2–3/D3–4/F完整必要文字，未B完整head评分recipe/D2全表/E像素/代码复现；C3提取连带D1T11读数可作反侧，不冒全部D。

每phrase单独headpool/softtopK、preprocesssink，support为softregion非binaryinstance/GTseg，原headscoring借用不当本篇全新发明。用同support池referenceimagefeature和generatedfeature作withinpromptcontrastive，负phrase不保证真实instance可分/不存在重复名词混淆；featurecos对齐不等pixelsemantictruth。

Scaffold referencephrase投影+peaknormalizedmask加权求和，不跨phrase归一，所以重叠数量/feature幅度也影响canvas，不能称幅度校准confidence。αzero初始化局部初forward相同，不保训练后函数；samplewiseBernoulli keepρ随trainingprogresscosdecay、独立diffusiontimestep，scaffoldactive/inactive共同训LoRAmodule+headadapter，frozenunderstanding不等训练数据/teacher无费。移除scaffold/head后部署interface相同，未测wall不能授任何SLO或全lifecycle免费。

Backbones BLIP3o x0 EVAfeatures/DiTcrossLoRA；Showo2velocity→x0patchifiedlinear/cleanlatentreference与diffusionheadLoRA；BAGELstudent实际finalLLMhidden→SigLIP而非全都x0，genMoE各层LoRA。injection首module/latentpositions，不改textpositions。纯ARimage-token不直接支持，F明确。

70ksyntheticEcho4opairs/5000steps/effective32/sameLoRAFTdata与steps；λ perbackbone在GenEval2试网格挑best，不能heldouteval完全未调。Supportofflineeachbackbone10h4A5000/4.2GB cache与materializedattention不容Flash；train4A5000约11h/其他4A6000约10h，历史model预训/合成imagecaption另有费。noexternalstructuralannotations限直接traininglabel，不等无外部prior/自动GT。

理解诊断800oracle由GPTImage/NanoBanana生成+edit、同Qwen3VL8Bjudge逐atom选+authorsinspection，不用训练/生成benchmark。选定oracle回答vs无图promptgeneration权限不同，原文不直接比较perception>generation因果；pseudoGroundedSAM仅stabilitynotabsoluteGT。未自己检查像素，不授allatoms确真。

Main800GenEval2/atomicity3–10各100/每prompt1image/defaultsampler，SoftTIFA Qwenjudge AM/GM非全atom成功率；3trainrunsmean±sampleSD非CI。4backboneSST>sameLoRAFT总体但BLIP8BVerb17.14劣21.22/20.34、ShowoVerb只局部恢复且低base，atomic7/8部分反退；不能全属性不伤。CoT/RecA调参方式不同reference不归同因果。T2三runphrase/scaffold/full控制，全GM最好但每category不全胜；T3GroundedSAM external GM16.84>SST16.05，77%gain是该single配置非等价。

T5persistentkeep1 GM14.28劣no-scaffold15.48，decay16.05有限支持train-testbridge；earlylayer选择也是single研究配置非普遍commitclock。T6uniform15.37/shuffled14.69/full16.05可支持phrase-spatialbinding有限受控增量，不证明allgeometry唯一原因。T7 4sample LPIPS/DINO距离非semanticdiversity/真实constraintvalidity，BAGELLPIPS不增/大于base不能免quality检查。

D3一trainingrun pairedpromptbootstrap非全部3runCI；D4preselected80prompts/3nonauthors/blindindividual/atommajority，agreement89%/κ.76；atomlevel+4.4/+7.0支持有限judge结果，allatomCI仍跨0。高atomicity整体仍难，F明确supporterrors未能识别，不按noise当真实label。Books具体owner/差额待比较，不预I/NC；必要支持与关键反侧足，不全attachment找贡献。

## Ch24具体差额/窄PRE

实际读3917–3959完整理解监督生成小节：2605.05781全局caption/feature辅助、NSP部署条件、ReViSE/自表示/ARtargetprefix、MLLM条件与LARC/图像预训交接。现文未承载phrase spatial support同时做局部对齐pool与暂时forwardcanvas、再撤除第二路的接口；不是仅“理解先验可teacher”主题差额。拟2605.05781独立marker后/“冻结理解模型也可以直接产生生成器的新条件…”前单段+本人note。

> 理解先验还可先限定每个短语的空间支持，而不只给整图一个语义目标：在目标图像上由冻结理解路径提取逐phrase的soft attention supports，用同一支持分别池化参考与生成表示做局部对齐；另一条临时通路把参考phrase特征铺回这些区域，调制生成中的空间状态。[一条受限结构自教学分支](https://arxiv.org/html/2611.18261v1#S4)让这份scaffold在训练中逐渐少出现、部署时彻底撤去，从而把训练特权与最终生成输入分开。Supports不是实例分割真值，重叠canvas的幅度也不等校准置信；BAGEL等主干实际消费hidden而非统一的去噪端点，特征/位置与adapter必须逐架构绑定。固定保留scaffold的反退、打乱phrase–region对应的控制支持这份有限接口，却不证明所有语义条件已因果对齐；部分Verb和高密度切片仍退。离线support提取、参考编码、全部辅助训练与独立成图回归均计费，撤去支路只保持部署接口，不等全生命周期免费。支持、撤除偏差或原能力不合时，保原生成目标、较窄局部对齐或已验外部结构条件，不让理解自评或同源mask兼任生成真值。<!-- source-family:SF-2026-ARXIV-2611-18261 -->

本人note拟：`SF-2026-ARXIV-2611-18261` — Daily2026-11-17；exact-v1§3–5.3/T1–7/A1–3/C2–3/D3–4/F必要，2+2+2=6，仅phrase spatialpool/临时forwardcanvas与部署撤除双通路差额深入。保support非GT/重叠幅度、BAGELhidden、λ同bench选择、offline10h提取/Flash限制、Verb/高atomicity/wholeatomCI反侧与全费；不采oracle诊断为理解>生成因果或无外部先验。未核B完整recipe/E像素/代码或复现；PRE/SAVE/fullselfread/同solePOST仅后到真实层，不预I。
