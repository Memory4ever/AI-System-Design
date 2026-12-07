# 2611.17585v1 — standard necessary, Books pending

Rethinking Visual Reasoning in Text-to-Image Reward Modeling，exact https://arxiv.org/html/2611.17585v1 / RAW_html_17585.gz，本日Mon16公开。2+2+2=6标准；准入因为固定image比较caption改变BT数据条件，抵消image-only加性nuisance并控制与VQA辅助loss/普通pairs的区别，非仅加数据或新榜。

作者实际§3主方法与T1、§4关键conservative/merge（4.3未完整呈现不采其精确结论）、§5机制/T2/5.1必要、AppB1–5/C4–5/D/G完整必要。现有RMs以同prompt两个生成image偏好可能混 aesthetics和alignment；CrossPairs同image正确/扰动caption，同BTreadout。r(x,c)=imageonly+residual的加性imageonly在score差严格抵消，但并不消除prompt-only捷径、语言负例偏差或所有美学关联，不由代数恢复“真实视觉推理”因果。固定imagecaption评价同训练结构需其他评价交叉，不当独立自然偏好全域。

data157209中ImageReward119765/76.2%，其余CLEVR/SpatialSense/TallyQA/ColorSwap/VSR，原标签/构造负例仍有来源监督，免新generation/human不免既有注释。章节称base Qwen3-2B VLM（按原文身份记录，未核weightsid），last9LLMlayers+scalarhead训、visionencoder/adapter冻，不把所谓fullFT说全模型更新；LoRA对照r8/r2与last4，3seeddataorders/8checkpoint不等24独立trainseed。merge读head取ft不插base零头，losslandscape不会授offtask准确率式7全局保证。

AppC4 noCrossPairs同setting preference66.3相等、visual78.4vs85.3，MJBench同prompt新imagepairalignment62.4→68；data/updates增加不是samecompute，不能全收益唯一归pairaxis。AppD相同来源辅助VQANTP65.2/82.2vsCross66.3/85.3，仍negativeperturbation/监督目标不同，CVRelation77.1>Cross74.5、SCAdd97.6>97.5反侧保。bestofn200subsets从同50候选抽不等200独立generatedsets；低n≤16收益小/可持平，不能宣全generator每n显著。RL SD3.5Medium10denoise/noCFG/8imgsβ1与SANA有限采样，noCross SDGenEval约46→39/full61.5；不把缺数字原正文SANA坏排版补成主文精确点（附录~56保估计）。

preferencesame66.3/LAIONaesthetic近.1差不是预注册等价或无审美损失证明（SANA6.50→6.41可降），有限proxy不代表人类所有美学。跨model阅读未采用未读AppF结论；数据比例容量固定、generative/pairwisejointRMs为未测，不外推CLIP/所有rewardhead。hardware/precision/全训练wall/服务SLO未核（NotDisclosed于采用证据），所有旧标注、负例、RM训练、BoN候选与RL/独立generations回归付费；未核代码/图像素或复现。

Books实际Ch31 64–90/172–190完整及两侧。BT score差/共同常数不识别绝对零已有，但未讲“同caption两image”与“同image两caption”改变哪个nuisance能被代数抵消、且可复用同BTscalarhead”的数据condition选择。拟仅这一小接口差额单段，不重复感知章节或写整套训练比率。请same sole先actual标准核，后续精确PRE；未写。

R38 standard已过。唯一Ch31在共同常数/BT梯度段后、“一个preference score小例子”前一段，精确PRE：

> 比较中固定哪一轴，也决定差值会抵消什么。文本到图像的普通偏好对固定caption、比较两张image，图像本身的美学或artifact差异仍可主导标签；另一条分支固定同一张image、比较正确caption与受控错误caption，并继续使用同一scalar head和Bradley–Terry loss。[CrossPairs的受限对照](https://arxiv.org/html/2611.17585v1#S5)中，加性的image-only分量会从同图像score差消去，但这不排除prompt-only捷径、错误负例或其他视觉混杂，也不证明学出了完整视觉推理。普通偏好与这种条件对可混合使用，须分别保存固定对象、两候选构造/标签来源与训练人口，再用不同pair结构及下游generation验收；局部属性切片仍有反退，近似相同偏好准确率也不是审美无损的等价证明。旧VQA标注、负例制备、增加的RM训练与全部候选/生成回归都付费，监督或净质量不合时，保可信原偏好对、独立视觉检查与较窄数据混合，不让共同项抵消替最终图文正确性签字。<!-- source-family:SF-2026-ARXIV-2611-17585 -->

本人note拟：`SF-2026-ARXIV-2611-17585` — Daily2026-11-17窗Nov16，6标准必要/R38，exactv1 §3/4关键/5/B/C4–5/D/G；仅pair条件轴与image-only共同项抵消差额深入。保prompt捷径/负例/额外数据预算、辅助NTP切片反侧、复用candidate与aesthetics非等价；未核代码/图像素/复现，PRE/SAVE/selfread/actualPOST依本日后到。不给Ch23/24重复机制。
