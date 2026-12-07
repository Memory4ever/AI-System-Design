# 2611.17876v1 — standard necessary

Delayed Effects of Temporary Weight Decay in Muon Pretraining，exact https://arxiv.org/html/2611.17876v1 / RAW_html_17876.gz，Mon16已核。2+2+2=6：临时正则撤销处loss不是最终效应/总shrinkage不定ranking→matched Muon early/late/continuation、固定范数relative-step回放与normswap→验临时控制须包含它留下的状态和真实训练终点，不凭windowend淘汰。非仅更好loss数字准入。

实际§3–8/A完整设置/H完整normreset/K3.4B表17–18与正文，§5.4局部近似递推条件已核；未B–G完整所有Gram/sweep/domain/推导、I/J全配置、图像素/代码或训练复现。采用Muonnorm/relative-step有限机制与horizon反证，不扩Gram全机制或所有domain相关解释。

162/405M/1.4/3.4B pre-norm/qknorm/RoPE/untiedembedding，mainReLU²、context1024/global1024sequence约1Mtoks/update、~20tok/param；FineWeb100B主要timing与scale、FineWebEdu replicatedmechanism，不混绝对loss。Muonmatrixmomentum.95/spectralnormLRadjust/noclip，embed/headAdamW不decay。LR.01前90%平后10%linear，main无warmup另10%warmup验证。matchedinit/dataorder/LRschedule，bestconstant仅试过grid非真最优。162–1.4B每run8H100或B200、3.4B5config32H100另两B200，precision/完整wall/硬件一致净费NotDisclosed，不授硬件性能或单位costscale定律。

decoupleddecay只指定hiddenmatriceswindow，撤除后公式同no-decay但W/optimizerstate已不同。early/late同durationcoefficient在平LR区总multiplicativeshrinkage同，finalsign相反；405M共finalcheckpoint-v相同postremovalcontinuation可反转早期排序，latecontinuation跨LRdecay不当完全同阶段。约同totalD匹配只初始权重缩放不匹配每次后续update乘积，不是matchedtotalregularization完全相同。162M长16kgrid选44%最长window仍未定位durationoptimum，迁1.4B不retune仅有限成功。

5paired162M early320windowfinal改善.0172vsnodecay/.0074vsbestsampledconst；1.4Btransfer关闭时+.26nats但约73%后赢/终-.0275vsnone/-.0264vsbestconst。3.4B44%transfer迟至94%才持续赢；fixed12320update转移比44%比例loss更好，两规则不同duration/D不可当同recipe。bestreference3.4B是none（两const更差），mean0shot常量可升即loss更差，不能loss等效所有能力。

relative-stepα=η||P_W⊥U||F/||W||F去掉与W平行decay分量，fixedprojectedupdate才严格inverse-norm。实际inverse-normratio1.17而αratio1.07说明update方向/大小也变；1.4B撤时norm12–16%到末60–66%，不代表最终函数接近或所有大小变异唯因果。approxrecurrence假定相邻Muonupdatenorm近同，κincrements相似使1/a²offset缓慢相对消退；162M多family核但非所有exact，1.4B无nodecayrelative-steplog不能直接验证同递推，squarednormgap实际可增长。

fixednormreplay用改Hyperball/每weightnorm固定初值、六family平均α轨迹，3replayseed下earlytrajectory优.022–.023vs原Muon.0171；swap只postwindow轨迹贡献.0181/.0221，withinwindow后回普通仅.0003。是该修改optimizer里有限sufficienttrajectory复现，不是原Muonnorm唯一necessarycause。H真Muonreset保方向/optimizerstate、六matrixfamily逐norm换counterpart，162M回收96%/消除97%、405M91%/71%，移小norm第一次loss反增后训练才赢；405Mnone原run5700hardwarefault，810reset取旧checkpoint/unchangedcontinuation另rerun同config，不能当单次无中断轨迹。

largerα非普遍好：window后继续.1decay反而小于停止decaygain；late同shrinkage有害，earlyLRboost增norm导致后续α小且三个boost都差，但不解释哪条α轨迹最优。AdamW162可利405不利，warmup不消延迟/162仅warmupwindow可tiebestconst。405M/1.4B下游未清胜constant，3.4Bmean五tasks升非每task都升；singletrainseed多数配置，只有A列5seed162/3seed405/4warmup/2family/3replay等重复，不把allplotpoints当replicates或scaledlaw。

Gramsecondary只采正文说明不同normintervention也有类似延迟、非rawgradient等update/需scale调强度，不采未读E完整radial-correlation因果数值。5.4“whatnormsdonotexplain”明确不知为何early/latebenefit相反，boundedmechanism不能替标准recipe。全部sweep/长训练失败支路、norm/α日志、replay/reset、hardwarefault重跑、下游评价与目标scale校准均计费；停止正则不等状态重置，不授任意全LLM或最佳coeff。

Books实际Ch28 Muon起始完整段/parameterization交接、方向尺度1304–1334、1507–1555完整scale迁移/horizonfree/WSqD/schedulefree/Dropout与GMixout交接读。已有stateidentity/目标horizon却不承载“临时weightdecay撤除后的normdeficit维持后续α/endpoint可能反向”的具体链；唯一 `TRAIN-PRETRAINING`，拟schedulefree完整closingmarker后/DropoutSchedule前单段，仅机制和评价horizon，不搬coeffgrid/新optimizer配方。

逐字PRE：

> 临时正则的关闭时点，也不一定是其影响的终点。矩阵更新的方向步幅相对于当前权重范数而定：一次早期衰减即使随后归零，留下的较小范数仍可能让后续相对更新更大，当前loss更差却在继续训练后反超。[受限Muon预训练对照](https://arxiv.org/html/2611.17876v1#S5)以固定范数回放相对步轨迹、在关闭处交换矩阵范数，支持这份残留状态参与后续收益；它不证明范数是唯一状态，也不解释哪条步幅轨迹最好。相同总缩小量不固定更新历史，早晚窗口还可效果反向；所以既要比较完整训练预算，也要另报关闭后相同继续长度，不能只按关闭处loss为临时干预排序。范数/更新日志、长程配对训练、重置/回放与目标尺度和下游回归都付费；更大的相对步不总更好，部分optimizer或下游也不受益。证据或预算不支持时，保已调常量衰减、普通warmup–decay与完整持出评价，不从局部范数关联或一次跨规模成功批准通用衰减系数和提前停止。<!-- source-family:SF-2026-ARXIV-2611-17876 -->

本人note拟：`SF-2026-ARXIV-2611-17876` — Daily2026-11-17窗Nov16，exactv1§3–8/A/H/K必要，2+2+2=6；仅临时衰减撤除后norm/relative-step残留与评价horizon差额深入。保replay改optimizer/averagedfamily、normswap非唯一机制、late反退/AdamW405反侧、单seed多数/无1.4B对应α日志及下游边界/全费；未核源码/训练复现，不授通用recipe。PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。
