# 2611.17658v1 — standard necessary

Imitation Policies Learn a Proprioceptive Anchor: A Predictive Law for Perception Noise and Its Closed-Loop Cost，exact https://arxiv.org/html/2611.17658v1 / RAW_html_17658.gz；Mon16已核。2+2+2=6标准：观察噪声下的局部读数敏感度下降，可能是cleanproprioception推测object的anchor而非部署鲁棒；与persistentoffset闭环反证形成具体设计修正。小模型/低维仿真仍能检验主线边界，不泛机器人应用提分。

实际完整§3–7必要公式/主表/假设与失败、未全AppA注册文件/外部artifacthash/BC附录或代码复现。Square/Can各200human示教/低维23obs、Gaussian只加objectposition并用cleanEE重算relative，objectorientation/EEorientation/gripper保持clean，非raw视觉扰动。MLP与diffusion都预测16执行8动作，40kstep/两trainseed，T4diffusion/多数MLPCPU；干净state有示教policy带来的信息不能假作环境独立sensor。

GaussianconditionalW|C/局部线性teacher/平方mean下α=V/(V+s²)，V以同learner/seed12mm已训policy的gainratio反推，再预报别noiselevel；不是从dataset无训练算V。单history iid的s²/n只在独立且相应充分条件，AR不套。Probe40train示教×5earlybeforegrasp，±5mmcentraldiff、diffusion8commonrandomdraw/去saturation并核cleanJacobian/competence；局部translationJacobian非全部policyquality。10registeredpredictions在.10/.05容差、MAE.025对classical .37是作者报告，其文件时序/hash未运行独立核。不证明多种smoothcurve中唯一法则。

Noiseinflation与anchor同α曲线，clean-readingbias可排前者但小bias不独证anchor=conditionalmean。原registeredbias错用conditionalvar、后改populationvar（MLP后验、Can diffusion先登记）保原失败，Squarediffusion偏差比公式小/无CI；κclipped1.27但未剪1.52/另noiselevel.08失验，不能认全calibratedposterior。UninformativeSquarex理论上.05但实际.37说明Bayes全域不成立；数据量50/100/200改变anchor，不将V当architecture常数。

Persistentoffset precontact与真实位移的相同输入链是条件identity，不直接等每policyrho=1；24noise policiesrho>α、22posthocCIabove，15competent可区分中8fullyfollow/7intermediate，原“全follow”registeredmixed。Realdisplacement只MLP运行、diffusion部分保护未排，grasp后不授identity。DiffusionCanperfectread成功1/.88/.65/.22随trainnoise、fastnoise下训练noise未优clean；MLPSquare反获益，不能泛噪声增强必坏。Can新9/18mm按已calibratedcurve预测成功成立，但trainnoise也预测同好，α因果未隔离；曲线用以往rollout费不是零样本全闭环诊断。

低维Gaussian/两seed/30–60episode宽区间、同placementpair与cleanpartner共享、不等所有episode独立；secondorderJensen pooling后验MLP/扩diffusion失败保。未读完整registration原件不称独立认证预注册，未核真实机器人/图像policy，全部训练、probe/diffusiondraw、历史successcurve、rollout/回归计费；无生产SLO。same sole R57标准通过，未SAVE。

Books实际Ch26 50–79完整闭环符号/执行接口与取证入口，3592–3634安全提交/完整masked-modality sensor及两侧读。现masked只说置零是OOD、差异不是因果与修正需gate，没有“示教中cleanproprioception的anchor会在policy自行闭环后失去对persistentoffset保护”这一数据生成链差额。拟`MULTIMODAL-EMBODIED-VLA` Ch26在SF-2026-ARXIV-2607-25516:end之后、完整“物理提交还要经过独立于actor的安全层……”前单段；不搬Bayes公式/全部预注册结果，也不写frame noise加trainingnoise的统一禁令。

逐字PRE：

> 即使不用置零、只在正常示教状态附近加入小幅感知扰动，较低的action sensitivity也不自动代表闭环鲁棒。示教者朝目标运动时，干净的本体状态本身可能成为目标位置的预测锚点；给物体读数加噪训练后，policy便可更多依赖这份锚点。[受限低维模仿对照](https://arxiv.org/html/2611.17658v1#S3)中，一份已训练policy的局部gain可用于校准其他噪声水平的响应，但不是从数据单独恢复真实posterior。部署时本体状态由policy自己的旧动作产生，持续读数偏移可能沿这条闭环共同推进，原示教状态上的衰减便不能承诺保留。独立快噪声、持续偏移、真实目标位移与干净读数下的任务成功须分别测；对偏移反应较小也可能只是跟踪迟缓，部分模型与条件仍有噪声增强收益。标定/训练、局部扰动探针、历史闭环曲线与新rollout都计费，所测高斯状态噪声不能直接外推像素policy、真实sensor或接触阶段。噪声支持、gain校准或闭环质量不合时，保可信状态估计、原policy与短chunk真实反馈，不由更平滑的开环动作或较低gain批准安全与通用抗噪。<!-- source-family:SF-2026-ARXIV-2611-17658 -->

本人note拟：`SF-2026-ARXIV-2611-17658` — Daily2026-11-17窗Nov16，exactv1§3–7必要、2+2+2=6/same soleR57；仅示教proprioanchor-v自主闭环的局部sensitivity判据差额深入。保Gaussian/linear/data域、V从policy校准、bias原错/κ及8full7mixed/MLP-vdiff未测反侧、α与noise混杂和全部费；不授全Bayes/普遍noise禁令、真机或安全，未核注册artifact/代码/复现，PRE/SAVE/fullselfread/actualPOST仅后到实际层。
