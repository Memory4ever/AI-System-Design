# 2611.18422v1 — Paged-State Gated-DeltaNet Tile

The State Is Not the Bottleneck: A Paged-State Gated-DeltaNet Tile on a Tri-Mode Multicast Mesh, Bit-Exact from RTL to Silicon；exact https://arxiv.org/html/2611.18422v1 / RAW_html_18422.gz，Mon16资格既有。2+2+2=6：state放不下不等state带宽主瓶颈→完整layer/matvec/control/state分账及board-vsim/数值-vbitexact揭示局部可行性→重审b1硬件资源投向与验证覆盖。actual§5/6/7.2–3/8/9完整必要，未§3–4声学前端实现或supp/archive代码/复现。数值shiftlimit实际bug只局部深入，非标题“bitexact”自动全硬件深审。

单tile逐token逐layer，custompruned/distilled369M Qwen3.5 .8B derivative，24层18GDN/6gatedattn，hidden1024/MLP1792/70k词表，权重未公开。state每head128²/11head，18层6.49MB，16bitexternal+18bitinternal/pad和headers后read+write25.98MB。744context wholemodel流量仅**按维度算**：231.84/337.12MB取决vocabheadINT4/bf16，state7.7–11.2%，kernel2.48%MAC；不是wholemodel实机测量。INT4group64/bf16scale/T[c]RNEcodebook逐权重match只dequant接口，不等model任务accuracy。

Pageout18→16mantissa丢2bit/exponent补偿，数值approximation和RTL/reference精确必须分开。软件两prompt×18layers×64token/25344headtoken，shiftmax3在layer1/head1/token45两prompt各需4bit引饱和，原writepasscounter0漏前级saturation；误差state.191/output.0515，不能由counter0授无溢出。修31/exponent仍[-12,8]与新counter/alltoken检查，72sim18layers×2prompt×W8/16全过，旧Test1只8token漏。软件31带pagingoutput.00643/state.00110与fp32，非真实任务质量或无限长误差界。

FPGAAgilex5/LPDDR4/nominal75MHz，sixplacementbuilds/Psolo和M完整mesh，各5programmingrun。**完整layer board用地址hash synthetic6.8MB权重**不是trained369M完整生成；realinputs kernelonlylayers0/1/10×2prompt各2run共12过，fullstateaftereachtoken比较/一bitexpectedflip检出。完整layer30×64token/再2×1024/22×16共54run，106920recordfields是checksum/counters/status不是每tensorword；selectedtoken与末token才fullreadback。5thdebugpause排latency，P12uninterrupted768records、M12×pair384records，不冒所有run独立模型样本/生产可靠率。

最终P median836555cycles/11.154ms：matvec62%/control25%/state13%含187cyclewriteack。M29.791ms/pair含mesh/scheduler不能除二当纯layer。Tileonlysim150MHz2.63ms与board不同clock/bridge，不能当实测；早build128burst6.7ms**predatesrepairs**不得拼成最终快且correct。board8burst.21beat/cycle≈1GB/s vsmodel6/7beat，权重delivery受限，stateW减半虽慢29660cycle但matveclanes倍增省81825；共用multipliers省DSP却耗ALM降Fmax，ALM才限制。moduloschedulecontrol428306→206283cycle有限同arithmetic，非wholemodel2.08×。

四repairs作为集合：shiftlimit、readycombinationalcycles、pager等所有writeack才dependentread、multicycleoperands寄存保持与timingexception。只前三尽管positiveslack仍P15/15失败，所以timingreport不是功能正确。修后setup/hold正slack+所有本测试通过仍不formalCDC：作者保未formalCDC/PEbackpressure会dropresult，不能bitexact标题掩盖。无attention6层/vocabhead/prefill实现/声学与tile并发/跨device互联，未测长context/taskaccuracy/实际power，.35Wvendor动态估不能实测。

拟Only：保b1此customhybrid/单layerboard与可复查失效-修复、state-vweight分账边界，不把state13%变普遍statefree或完整LLM配置建议。新证据确实改变“state装不下必主瓶颈”的本工作点判断，但当前没有全模型consumer测量/真实训练权重board吞吐，全部layer/token模型成本不能由单tile时间线性外推。数值/RTL/board验证差异作为该artifact具体反证保留，不为搬成熟roofline/ACK/timing原则强造Books缺口；不冒现书已有具体tile算法。具名consumer/不同batch-state布局和完整真实权重测量可重开。全部distill/适配、groupquantcodebook、RTL编译/各seedprogramming与状态搬运/验证费保，非GPU/CPU通用优越。标准6/Only待sole核，不预闭。
