# 2611.17930v1 — Token2Tile standard necessary

Token2Tile: Token-Wise Sparse Attention with Tile Execution through a Low-Rank Space for Video DiTs；exact https://arxiv.org/html/2611.17930v1 / RAW_html_17930.gz，Mon16资格已核。2+2+2=6：query个体偏好与GPU tile吞吐粒度冲突→低rank交互空间内逐query选keyclusters、querycluster执行union并仅对union外补逐query residual→不能用名义稀疏预算、共享代表或去尾来代真实执行/近似误差判断。

实际完整题摘、§2–4.5、AppB完整评价细节与A2完整误差界；未全A1/C、代码或复现。§3.1 positive-definite secondmoment下matched projections最小化QK转置Frobenius误差，非各自重构Q/K，未采全A1证明/任意singular实现。128→32空间同时服务clustering/scoring/residual，投影每request固定，结构每4call刷新，reuse使用当前QKV，不缓存旧attention output；CFG无条件沿用条件结构，不是每支独立最优。

每query选够bN的整个keycluster，再union到querycluster并保pinned text/audio exact；wholecluster与union使实际ρ大幅高于b。2.5% H3 T2V实际16.5%，预算1–5%对应H3 12–32%/Wan8–26%，不宣称98%算力省。Residual严格union补集防重复计入，近似centroid指数weight/value sum与exact共同分母/LSE。A2界仅omittedlogit最大误差ε<log2时更紧worstcasebound，不授每输入真实误差必更低/视频质量保持。

离线dense probe error注入+DP四窗口budget假设windowerror可加，nominal总budget非实际wall严格预算；校准/矩阵分解/kmeans/排序/packing/workspace均费。refresh4不普遍最优，8stepdistilled改1；H3在同kernel时间加budget收益大于更频繁refresh，不能说重建越勤越好。固定低rank原空间某captured SNR更好0.1–1.5dB，正文32D只是费/质取舍，不普遍精度优。

MiniMaxH3 243frames1344×768/Wan2.1-14B81frames1280×720；8H200 Ulysses8/SGLangDiffusion。PSNR/SSIM/LPIPS对paired dense视频，不等human自然质量/语义truth；VBench维度差<.5不证明等效。主1.48–1.54E2E为pairedrequest ratio，kernel7.9不是E2E；8step4GPU模型E2E仅1.03–1.11。精度/完整生成seed数/并发/SLO在所读必要正文NotDisclosed，H3视频消融124frames两seed/prompt不是全部243frame主设置。

AppB baseline保各自denseprefix：SOL/SubBlock10而ours12，匹配12可给基线PSNR+1.2dB；不同dense-layer保留，SubBlock Wan未单独调参。equalρ capturedhead对齐不消所有kernel精度路径差：部分规则FP32 reference，realkernel另测；H3 pinnedcontext除官方EAR，EAR最小ρ约10%会超过低目标。kernelCUPTI duration计GPU结构费但**排host费**，非真实requestwall。1.7–3.4GiB/rank workspace不可漏。

§4.5完整反侧：sharedselection T2V+0.04而I2V−.99；per-tile unionbudget T2V+.16/I2V−.08（SE.14），故不能授逐query selection本身普遍必需。无residual时perquery反劣shared .4–.5dB，核心联合分责不是全独立正效应。unionderived allocation对固定summass rule有小收益，但globalgreedy仅H3局部+.07；ρ公平不等全部kernel总费。cluster大小/刷新有不同speedquality，不把128/32/R4当可迁移最优。

Blindstudy允许author参与、按attention/playback筛，score含tie半分；vsEAR单项55[50,57]不显著压倒，汇总SVG2/EAR56[52,61]不授每cell。视频bootstrap按prompt5000，human CI按rater；不是训练seed uncertainty。具体Books待owner差额，不预NC/整合。

## Ch14具体差额/PRE

实际完整owner读取DSA两段/MoBA两段/LSA两段/SLA2/SVG-EAR/AVQ及count修正与可见性小节交接。已有共同归一/centroid补偿和候选并集，不冒原创差额；新是逐query选支集到querycluster执行union后，residual必须取**实际执行union**补集，名义budget由个体消费转为group执行导致ρ膨胀的接口。拟在SVG-EAR完整段后/AVQ完整段前单段，不写Ch49核实现。

> 选择粒度与执行粒度还可分开：每个 query 先挑选 key clusters，再让一组相似 queries 精算其选择的并集，未精算部分仍以每个 query 自己的权重读取代表点。[受限视频算子](https://arxiv.org/html/2611.17930v1#S3)在较低维的 Q/K 交互空间中完成这些决策，但 residual 必须取实际执行并集的补集，不能仍按各 query 原选择补偿，否则会重复计入其他成员带来的 keys。整 cluster 与并集会扩大真实读取，因而要分开名义 per-query budget、实际 pair density 与完整时间；较紧的尾误差界也依赖被省略 logits 的近似误差，不保证逐输入更准。残差、重排、投影与结构刷新均付费，逐 query 选择也并非在全部视频对照胜过共享选择；密度、质量或净预算失配时，扩大读取、减少结构复用或回 dense，不能由很小的名义预算批准等比例省算与生成质量保持。<!-- source-family:SF-2026-ARXIV-2611-17930 -->

本人note拟：`SF-2026-ARXIV-2611-17930` — Daily2026-11-17；exact-v1§2–4.5/B/A2标准6与queryselection→groupexecutionunion→实际补集residual差额深入。保b-vρ、joint消融反侧、denseprefix10vs12/FP32reference-vrealkernel/host排费、8step净速缩小及human单cell不显著；不授逐输入误差保证、低rank精度最优或名义budget等比例省算。未核代码/复现；PRE/SAVE/fullselfread/same sole POST依本日实际记录。
