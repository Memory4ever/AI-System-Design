# 2611.17824v1 — standard necessary

TailGuard-GDS: Tail-Safe Control of GPU Storage Data Movement，exact https://arxiv.org/html/2611.17824v1 / RAW_html_17824.gz；Mon16已核。2+2+2=6：少hostcopy不保GPU可见tail/isolatedstream最佳不保joint→同GPU-buffer endpoint/同achievedload反序、backend/shape/eligibleplacement分phase→GDS为有条件路径而非默认全局优。Tail-safe为性能目标非安全标签release，标准必要非全深。

实际§3–6完整必要、5表/figurecaption数据、A2/B1–2/C1–3核心counter；未A3/D全库存/原始图像素/源码、复现或真实GPU。3节设计承诺与B/C/A实际实现范围分清，不把controllertext强安全/生产SLO当证据。

GPU-buffer commonoperation含相同file/range/bytes/placement与readGPUready/write相同可选durability，GDSnativecuFilecompatfalse vsdirectpread/pwrite+pinned+CUDAcopy；控制semanticcompletion不能只按storage syscallreturn比较。controlcontextphase/readwrite/logicalshape/GPU/eligibleplacement/priority，planbackend+issuedshape+placement；固定文件不得偷偷迁移/改RAID，未公开alternative仅作为context。scratchprobe同filesystem不同文件，更新profile不读改appcontents；drain旧请求/allpersistentbuffer注册成功后activate、失败rollback/orderedfallback并reportdegraded是设计接口，不由checksum测试授全错误域线性一致/持久性。

关键实际B表：U默认0/throughputratio默认0/尾guard默认disabled/cooldowndefault0，confidenceguard对prevalidatedapp profiles禁用；只有指定experiment启用.90bandwidth/explicitSafety。刷新eventdriven/contextinvalidation非periodicstaletimeout。FSDPlauncher预定readhost/writeGDS并trace核是app固定phase-map，不是从Fig7两write样例在线发现read/write。Pressureexperiment外给state label、边界选profile/等5s后timed，非自动detect/adaptwall。主设计λuncertainty与deadlineconstraints不能默认所有实验已完整部署。

平台8H10080GB/twoXeon8558/96physicalcore/4NUMA/ext4sixNVMeRAID0不对称2+4归属/Linux5.15/CUDA13/driver580/GDS1.15/nvidiafs2.29.4。E1samefiles/buffer/durability/logicalvolume，36satshapes×3repeat，matchloadcommonrate0.5/.75/.9mincap：108cases里100 achievedratio within2%，8不匹配另列，100内84host p999优不推所有GDS慢。placement换GPU4时winfraction16→56%说明局部topology条件。各stagep999独立不是可加，storagecall差与NVMe队列差不唯一因果归hostcopy。

A2长run5models实际随机初始化49–112M（非相应大预训产品模型）、hidden768/sixlayers/vocab8192/bf16seq128/micro1/global8/ZeRO3paramNVMe但optimizeroffloaddisabled。nativeparamSwapper活动仍在；TailGuard另控frameworkGPU-buffer payload hook，每step1reload+8offload/64–256MiB，不能把所有收益称真实模型optimizerstate自动迁移或真实大LLM offload。FSDPranklocalshard真绑定与DeepSpeedpayload需分开。

主5.1口头同步slowestrank/一般bootstrap与C具体不同，采用C明示：FSDP每repeat池ranklocal行p95然后repeatratio CI；long32step×4rank=128rows/notmaxrank每logicalstep。DeepSpeed每run2048rankstep poolp95、三runmeanSD/pairedgain，不授synchronizedcriticalpathtail如maxrank；pressure256pooledranklocal/window，不能把token/s按rankwall推实际全局完成吞吐。FSDP18.4%CI只≤8repeat ratios不独立重采128rows；短warm6–8step不授极端tail稳定。

T1TailGuardvsfixedhost7.9–24.6%为所控payloadmixedrun，T2BERT fixedhost extra-3.3%表示反胜joint，不能说所有策略处处更差；tunedAIO15候选screen后独立pairedrun5.6%step reduction，607screen与668.9confirm不同不可混比。throughput+6.1%是C3估算mean rank-local formula非系统吞吐实测。Fig15joint满足4shapeforegroundSLO/background3GiB/s限其workload，独立profile不compose支持受控边界非保证所有SLO。

Persistentoverhead与processisolated4.6–5.19倍率分开，长期persistentfixedGDS/TailGuard1.002、host .999近parity；不能把isolated倍率当onlinecontroller加速。30min120blocks/60decision/56oracle与四mismatch累积p999regret53μs是经验有限，不是pathwisebound/零失败保证。lookup6.1μsp95/switch37.6μsp95、calibmax23ms/cold109ms；C3chargeback是post-run向p95标量加均摊费用，不是新trainingrun/rawsample加入，不用5.55%声称完整最差冷启动实测。全部profile探测/候选space、buffer/pinned/registration、shape/placement回归/失败恢复和真实train质量/E2E工作费保。Books待具体owner，不默认全文appendix。

Books实际比较：Ch39 offload完整容量/访问角色/NUMA与层流式生命周期段承载训练状态owner和更新语义，本文不改ZeRO状态owner；Ch54扩展层级完整读取窗口/有损window/StrataFlux/经济可行集/uGDS/DeepInfer段已读，uGDS明确DMA-v-host提交者和completion，但未承载同GPU-buffer完成端点下backend/issuedshape/placement随phase联合选择、单流最佳不能组成共享SLO这一具体差额。唯一owner `INFER-GPU-MEMORY`，拟uGDS完整段后/统一内存DeepInfer前一段，仅该差额局部深入，不搬训练配方/全部controller框架。

逐字PRE：

> 即使提交者和buffer寿命已经明确，直接DMA也不自动比host staging更适合当前阶段。比较路径时，读应到同一GPU buffer已可消费、写应满足同一可选持久性要求，并固定文件范围、逻辑bytes与顺序；仅比较存储调用返回，可能漏掉host路径的复制，也可能误判直接路径的排队尾部。在这些共同端点上，backend、实际发出的请求shape与允许的placement可以按读写phase联合选择；共享设备上的各流单独最优，也未必组成满足前后台目标的组合。[受限GDS对照](https://arxiv.org/html/2611.17824v1#S5)支持这条条件分支，而不是GDS普遍较慢或在线控制器已保证所有SLO：应用实验含预验证固定phase-map，压力切换由外部state label触发，rank-local step尾部也不等每步最慢rank的尾部。探测/校准、buffer注册、host与GPU复制、切换排空及失败回退均须计费；拓扑、负载或完整端点不匹配时，保留固定已验路径或host staging，不用少一次copy签发端到端训练/服务收益。<!-- source-family:SF-2026-ARXIV-2611-17824 -->

本人note拟：`SF-2026-ARXIV-2611-17824` — Daily2026-11-17窗Nov16，exactv1§3–6/A2/B1–2/C1–3必要，2+2+2=6；仅共同GPU-buffer端点/phase联合path-shape-placement差额深入。保achievedload人口/外部pressurestate与固定phase-map、rank-local-v-slowest-rank、DeepSpeed额外payload与小random模型身份、标量chargeback非新run及全费；不授全自动tail-safe生产SLO、完整训练状态迁移或普遍GDS反退。未核源码/复现；PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。
