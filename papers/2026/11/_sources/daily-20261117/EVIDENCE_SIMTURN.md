# 2611.17827v1 — standard necessary

SIMTurn: Lightweight Divergent Subgroup Scheduling for Intra-Warp Synchronization，exact https://arxiv.org/html/2611.17827v1 / RAW_html_17827.gz，Mon16已核。2+2+2=6：stack固定路径次序可使资源持有subgroup不可调度→compiler yield+bounded subgroup mask/PC池、保原IPDOM→无需每lane独立PC也可在明确容量/覆盖/公平/驻留条件下进展；非所有GPU或所有LLM kernel已支持。

实际§3–6完整必要，4.1–4.5状态/Alg1/coverage/progress和5.1–5.4反侧含表2/figurecaptions全读；HTML引用中有畸形整份bib嵌入，移除cite块恢复5评价setup必要正文，未将截断输出签已读。未读代码、RTL核验/运行、图像素、完整旧相关研究。

运行/pending/parked各有mask+resumePC，perlane operands仍原寄存器，不是复制register上下文；pending同resumePC才可合并/restore，done/inpool防重复/复活。pool按K存，不等perlane ITS，原IPDOM栈仍在且任意nested split/join交错未证明。yield仅scheduling不授hardware memory fence；sideeffect+memoryclobber仅约束compiler motion。pool读延迟一cycle期间warp active-stalled，CTA不得把未安装state的slot当free；真实完成还需无pending/pool/inflight。

MayBlock认nativeatomicrmw/cmpxchg/amo/lr与callee名atomic，不证明真blocking，loadpoll/indirect隐藏接口可漏；仅exit-on-succ0/vx_pred_n加yield，反向分支只有predicate，故不能把所有atomic loop自动覆盖签通过。progress五条件：所有潜在blocking有yield、pool够K、公平最终选每pending/park、解除依赖工作已resident、app无循环锁依赖；当前pending优先再FIFO本身不能从文字推出无限pending流下公平普遍定理。机会不保每lane赢锁，boundedcapacity超额无spill/watchdog实现，只extension。

Vortex RV32IMAFC RTL/Verilator单core八warp，W4/8/16/32且SIMD随W、issue1，16KiB4wayI/Dcache无L2；LLVM-Vortex20.1.8/O3/PoCL/OpenCL。IPDOM_SW同步内核已改为localworkitem序全串行操作，SIMTurn自然代码加yield、ITS自然代码无yield：lockprotocol与输入同但不是三者同代码，2.7x不是与原deadlock未完成基线的普通加速。devicecycles含dispatch/runtime排host编译与传输，不授E2E训练/LLM推理收益；host finaldata/releasedlocks与orderdependentCPUreplay仅这些workload正确性。

9同步/4control；BH-ST最高2.7x/warpinst .11x，CP-DS少指令却只cycle匹配；TL-CG/AM-CG/ATM单争用点SIMTurn反慢，TL-CG2.2xcycle/3.3xinst，无独立subgroup时yield是纯费。control跨四W平均within8%非每case上界。defaultK=W32时HTpeak2、LCList6、ATM10，K<=8 ATM180swalltimeout不前进，K16恢复；capacity不够不仅吞吐下降。HT高争用yield4878→49但meanlive仅1.04–1.11，开销多由切换频次非仅池大小支配。

ASIC仅scheduler后综合Yosys/OpenSTA/ASAP7LVT800MHz，非全GPU流片测功耗；area含cell+SRAM，SIMTurn1.17–1.24xIPDOM、staticpower1.05–1.25x，ITSW32area1.91x/maxfreq775miss800。FPGA BRAM设计说明与ASIC面积口径不拼；K配置/基线全状态与硬件范围保。W16以后两者geomean均可输软件串行，不能抄ITSlevel性能普遍胜出。全部compiler覆盖/状态池/切换/内存同步、host和真实kernel回归费用保，无token吞吐/模型质量/SLO实验。Books待具体采用判断，不强搬新GPU子架构。

Books实际Ch49完整图合法性/stream与生命周期/DesignInTiles/TinyDejaVu/tilegraph仿真/Petal/Allo链已读。现tilegraph实际group与buffer依赖承载合法issue，但不等资源持有路径在SIMT固定序下有执行机会；Ch54扩层级/uGDS处理数据与buffer，不应占用其owner。唯一 `INFER-TENSORRT-LLM` execution合法性，拟tilegraph完整段+source marker后/Petal前一段，差额只“允许执行≠最终可被调度”与bounded subgroup能力合同，不搬microarchitecture全章。

逐字PRE：

> 依赖已经满足，也不代表解除等待的那条路径最终有执行机会。共享warp程序计数器、按栈顺序执行分歧路径能省控制状态；但若正在自旋的subgroup挡住已持资源的兄弟路径，数据与内存次序正确仍可停住。一条[受限compiler–hardware分支](https://arxiv.org/html/2611.17827v1#S4)在等待循环暴露yield，并以有限的mask/resume-PC池保留可恢复subgroup，不必给每lane独立PC；yield只提供调度机会，不替代同步协议的内存排序。该进展条件还包括等待点确有yield、池容量足够、公平选择、解除依赖的工作已驻留及应用无循环依赖；当前编译识别和特定分支方向并不覆盖任意循环，池不足在受测用例中会停滞，任意嵌套重汇合亦未获保证。新增控制状态、编译覆盖检查、切换及真实kernel正确性和完整费用都须验收；单一争用点下切换可能纯增费，条件不成立时保软件串行、已验同步模式或硬件明确支持的调度，而不是从更细粒度或少量控制状态批准任意GPU kernel的进展与净速。<!-- source-family:SF-2026-ARXIV-2611-17827 -->

本人note拟：`SF-2026-ARXIV-2611-17827` — Daily2026-11-17窗Nov16，exactv1§3–6必要，2+2+2=6；仅合法issue-v调度机会/bounded subgroup进展条件差额深入。保MayBlock/branch-orientation覆盖、K不足stall/公平假设、yield非memory fence、任意nested不保证与单争用反退；RTL单core及scheduler后综合非实GPU/LLM运行，IPDOM_SW软件串行与device-only周期口径不拼。未核代码/RTL或复现；PRE/SAVE/fullselfread/same soleactualPOST以后到实际层。
