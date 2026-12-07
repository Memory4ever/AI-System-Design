# 2611.17991v1 — two-state overlap

LACCO: Local Accumulation with Computation–Communication Overlap；exact officialPDF RAW_pdf_17991.gz / REQUEST_pdf_17991.json，HTML404已恢复非外阻；Mon16资格既有。2+2+2=6：localsteps降通信频率却outercollective/update仍阻塞→两参数/两stage错开localcompute与sharedglobalpseudogradient，使各replica outerstate一致→overlap须计更新所消费的state/optimizer身份，不能仅延后旧gradient或用local correction而称同同步轨迹。

实际PDF pp1–10完整main、p18 B2/B3、p32 timingD、p33–34 E1–3，p9主T3/T4渲染目视核 /tmp/nov17-lacco-p9.png；未全proofC/其余Appendix/代码或复现。无需把34页都读完。

§3同分布data/iidreplicas，两state交替H步stage，各持inner与outeropt；lookahead与main会用当前pair的不同起点pseudograd，main平均两个sharedgradient，outer所有replica同update不等localinner全时一致。作者nostaleness指不消费前outeriteration delayed梯度的此配对定义，不意味着同起点SGD/DiLoCo/θ与tilde相等或算法无任何历史依赖。双stage2H需相应减少iteration才matchsamples/communications，不能说同迭代免费多H。

仅一innertrajectory active但另AdamWstate/outermomentum需CPUoffload/prefetch，stateavg是具体算法选择：rewind3.029/shared3.008/avg2.988，非所有optimizer持状态均等价。E1末θ≈tilde观察不能证明全程相同/validation平均等价，参照其它drifting方法eval前平均而oursθ，必须保eval身份。

Theorem1 smoothlowerbounded f、无偏有限variance、iidreplica、两inner/outer**SGD**、βL≤1/30与outerη30；不是AdamW+Nesterov empirical保证，原“withoutlosinggenerality”不采。rate bound有βnoise floor，finite fixedβ不授任意T梯度归0；未全C证明不签全constants/最优收敛。heterogeneousdata/stragglerfailure/quorum与任意异步未来，非已解决弹性容错。

134/325/500M Llama3style/2048seq/Llama2tokenizer/FineWeb、20×params tokenbudget/65.5M heldout，A100/H100 mixedprecision（未细化全部tensorformat）；globalbatch64或128，K2–16/H5–75。B2调参134M/H30/K4而scale只部分lr改变，Delayed outerlr按Eager除4不是全独立同规模穷举；无seed/CI/main各异任务全优保证。T5 H5 Delayed3.040好ours3.077，T6K2 Eager2.946好ours2.953；大H同DiLoCo差增，T4多下游Eager仍好，保lowestloss≠所有task最好。

Fig3 wall为H10050%MFU/bnet10GB/s/bCPU3GB/s**模型模拟**，Hhide19依赖参数同比例/fixedbandwidth/MFU并忽略optkernel，不全硬件规模无关。T3另实机4A10080GB PCIe/500M/H30/低inter-node0.5/1/5Gbps，Tround DiLoCo101.17/76.38/56.66s vsCPU54.05/53.21/53.00、GPU53.62/53.08/52.95，最高1.89是该round吞吐，不是同quality终训time或10GB/s simulation实测。

E3 mem37.9GiB→40.3offload/56.1GPU，offload不零内存/host成本，吞吐145.5–148.5ktok/s对比有限档。Tinner51.6s ≥ comm+outer才隐藏；重叠窗口不足仍等collective不是自动网络无stall/无stragglers。原identical/zero penalty只是近似观测，53.21vs53.08非数值完全相等。资源/训练调参/全trajectory/最终quality回归均费，未验证源码或运行。

具体Books待owner差额，不预NC/整合；安全域一般分布式优化。

## Ch36具体差额/窄PRE

实际Ch36 GlobalBatch至time-to-quality完整两侧、二阶stateoffload/版本一致性完整段已读；并定位全文无LocalSGD/DiLoCo机制链。已有optimizer身份与overlap窗口通用分责不能冒已承载两参数outer更新；差额为减少同步频率后完整outerpath如何与下一local阶段重叠而不改为replica-local outercorrection。拟GlobalBatch小节“只报告GPUs增加…”完整段后/“并行策略目标…”标题前单段，够解释旧方案与分支，不新增结构。

> 低带宽下还可减少同步频率：让各副本从共同参数做若干 local steps，再把本地位移当作 pseudo-gradient 聚合给外层 optimizer；这已改变了逐步同步 SGD 的优化路径，不能仅按相同 global batch 宣称等价。外层聚合仍会阻塞时，一条[受限双状态分支](https://arxiv.org/abs/2611.17991)交替计算两份参数的 local trajectory，让前一阶段的通信与后一阶段计算重叠，再以同一组全局聚合量提交各副本共同的 outer update，而不让各副本用自己的 fresh correction 各自更新。这里的一致只指 outer 参数在副本间相同，作者的无陈旧也针对这套 current-pair 算法，不是复现原同步轨迹或让两份参数始终相等；两阶段样本数、inner/outer optimizer 状态及动量平均必须共同分账。额外 state 的 CPU 搬运只有在 local compute 窗口足够时才能隐藏，所给 SGD 收敛条件不自动担保实际 AdamW/Nesterov；不满足带宽、容量或独立质量目标时，保普通同步、较少 local steps 或已验 local-update 路径，不以较短通信轮时间批准同质量训练净速与故障容忍。<!-- source-family:SF-2026-ARXIV-2611-17991 -->

本人note拟：`SF-2026-ARXIV-2611-17991` — Daily2026-11-17；official exact-v1 PDF pp1–10/p18B2B3/p32D/p33–34E必要，p9T3/T4目视；2+2+2=6，双参数current-pair/sharedouter-vreplicalocalcorrection接口差额深入。保双stage预算/optimizeravg、SGD定理非AdamW、H5/K2/任务反侧、H100模拟-v4A100低Gbps实测、host/GPU容量与overlap条件；不授原SGD轨迹等价、全程参数一致或容错。未核全C证明/代码或复现；PRE/SAVE/fullselfread/same sole POST以本日实际层为准。
