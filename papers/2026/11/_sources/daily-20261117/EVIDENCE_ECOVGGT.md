# 2611.18099v1 — pinned-key computation and cache

EcoVGGT: Pinned-Key Inference for Efficient and Streamable Feed-Forward 3D Reconstruction from Long Videos；exact https://arxiv.org/html/2611.18099v1 / RAW_html_18099.gz。Mon16资格既有，currentv2 Eco3R改名不回投v1。2+2+2=6：多视图全帧joint attention平方成本/稀疏近似→固定共享pinned keys使独立attach复现同keys改写图、线上重pin→缓存精确性与几何质量/版本对齐分开。实际§3–5/T1–5、S1/S2、S3 Metrics/CI、S6 layout/trainingseed/结构/位置反侧及Prop1完整proof、S11。先前大输出未见不算读，本次分段重取完整上述必要。未全S3/S4/S5/S7–10/视频/代码/复现。

所有frame global只读31均匀pinned frames；pinned自己只读pinned。按globalblock输入存H而非已全部K/V，attach再projection，非任意fullattention cache。Prop1 induction仅相对同restrictedkeys jointpass exactarithmetic且firstframe pinned；camerahead须两边同frames。VGGT offline camerahead末尾读全部frame，online只passframes，不能推原全帧图不变/任意跨framehead可分。S6 FP32 48/6例VGGTpose bitexact/depthmax6.9e−4，π3pose2.7e−6；batch32/128均8倍数能bitexact只实测配置，不授任何precision/orderbitexact。

CacheLMT tokens VGGT BF161.5GB，attachoutputs offGPU；globalquery-keycountNMT²线性，完整网络非只有attention，camerahead/全部输出与host存储不被常数GPU推成总内存常数。训练free仅pinnedinference；VGGT主结果另refocus76M/6.5%weights，195非evalScanNet2000steps3.6GPUh。不把整个82%结果称零训练。

Online每κframe重选≤32 pastspreadkeys、重新pin/cache，再emit滞后区间；跨passdepthmedian尺度clip[1/3,3]，π3另rigidfit已emitpins，非旧cache可对任意新keys直接续用。κ32/lag2VGGT、lag0π3，有未来候选相对被emitframe，非零lookahead。参数先3evalscenes后10traincheck，保选择泄漏。Cost N/κ pin+Nattach；first/median latency和throughput分母不同，理论framewait非墙钟SLO。尾finalpassflush。

FullmainT1–5明确50ScanNetscene/ATE<.2m，median与per-scenepairedWilcoxon；S3采用FastVGGT similarity alignment后再移首pose，非standardATE。深度逐图medianGTscale，点云GTpairfit+ICP，不能纯metricgeometry真值。2k/4k有47/50短于4k，median1420仅3真4k，不说所有4k。500/1000OOM可unifiedmemory计accuracy却omitcost；2k/4kOOM计failure/costmedianfit人口。

One80GBA100/518×392大多FP32weights+BF16autocast，VGGT同BF16weightshead；某些baseline异resolution/precision/head/官方计时代码，非全同algorithm isolating。CUDA同步计时含framecopy+outputconvert不含decode/resize；memory排inputframes/host，energy只GPU。VGGT-SLAM改allframekey且seed0，LASER未optionalclosure。可采同backbonepinned-vfull、同config contentkeys-vspread等有限控制，不照普遍21baseline支配。

VGGT70→82六scene不丢，pairedbootstrapgain4–22points/McNemar.031；refocus72→82gain0–20/.125，不能声称显著SR增益但误差有限改善。3trainingseeds80/82、online76/78；其他不自动seedCI。π3同47/50成功不等误差等效，relative4–11%更坏，125keys缩差但更贵；standardATE38/35scene更差。Online无显著ATE差不等offline等效，TUMstandardATE+39/36%，11/12更差。SyntheticNRGBD/Replica refocus退/相机FOV towardtrain，不能通用band微调recipe。

S6同设置spread-vdescriptor/draws/jitter/cluster/longgap有限覆盖证据；notcontent一般无用，KITTI无loopclosure163.9m、recent105.6、LongStream65.1，直接反驳均匀全pastkeys普适。Refocus训练jointkeys与pinnedkeys各有匹配误差优势，不是inferencestructure唯一机制。反转单block/reverting是干预诊断非co-visibility因果唯一证明。

AlignmentScore90percentileKL(u||a)低值报警；AUROC.91fullVGGT/0.78refocusedpin非部署threshold通用校准。S11 1kthreshold9.09只57%detect/11%FPR，π3failed33.5/success33.1不能检。不可将score作几何可靠性证书或全backbonefailure detector。未采S9全阈值/部署graph；Books具体owner待比较，不预NC/I。

## Ch23具体差额/窄PRE

实际读4140–4169原几何资格/高分辨读取，以及4410–4457完整参考问答/离线分组/多样性分组/流式参考/跨传感器/缓存递归与对象身份交接。已承载共同首帧不保尺度、活跃KV与地图分账；未承载pinned自身闭图、所有attached只读此图使分批相对改写图精确的接口及重pin版本失效。拟2607.01885完整段和独立marker后/“当图像只能随时间到达时…”前一段，不重复全band微调/阈值recipe。

> 另一种分解先固定一个所有视图共享的参考集合：让参考帧只读取彼此，其余帧在每个跨帧层只读这组参考，不再相互交换信息；先保存参考在各层的输入，再独立批次附着其余帧。[一项受限长视频分支](https://arxiv.org/html/2611.18099v1#S3)证明的是这份定向读取图的分解：参考自身闭合、首帧身份及相机head两边读到的帧一致时，精确算术下分批可复现使用同一参考集合的joint pass，却不等于原全帧attention无损。少量均匀参考在室内的有限优势也不是内容选择永远无用；不回访的户外视频有明显漂移，更多参考还可改善部分相对位姿。在线更新参考时，应重新计算该集合的逐层缓存，并把pass、参考身份及尺度/坐标对齐绑定到输出，旧cache不能直接解释新参考；已发出的结果仍是估计，不由对齐或attention分数认证真几何。重pin、附着、head、跨pass对齐和输出存储都计费，固定活跃缓存不限制累计地图；参考覆盖、精度或净费用不合时，保全局/较短视组、近期参考与显式loop closure或可信几何核验，不由分批精确性批准无限稳定的流式地图。<!-- source-family:SF-2026-ARXIV-2611-18099 -->

本人note拟：`SF-2026-ARXIV-2611-18099` — Daily2026-11-17；EcoVGGT exact-v1§3–5/T1–5/S1/S2/S3 Metrics+CI/S6必要含Prop1完整证明/S11，2+2+2=6。仅pinned闭图/附着分解与重pin缓存版本接口差额深入；保同restrictedgraph/camerahead条件、数值/GTalign/短于4k人口、online重算/lookahead/尺度、KITTI与相对误差/score失效及完整费用，不授原fullattention无损、任意模型/场景稳定或物理安全。未核代码、视频或复现；PRE/SAVE/selfread/同sole actualPOST按后到真实层，不预I。
