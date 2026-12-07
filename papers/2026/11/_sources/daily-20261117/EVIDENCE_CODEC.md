# 2611.17526v1 — standard necessary / targeted consistency change

User-Schedulable Approximations for Quantized Tensor Programs，exact https://arxiv.org/html/2611.17526v1 / RAW_html_17526.gz；Mon16本日公开身份。2+2+2=6标准，真实q8_1一致性变化只局部深入§6，不默认全compiler/appendix。准入链：算法数值近似与布局/执行排程容易混合 → 显式codec两半与离线cut、可选roundtrip/误差契约和derivedsum反例 → 重考虑producer/consumer/staging的许可边界，不仅少代码/加速数字。

作者实际§3全部/§6全部/§7.1–3/7.5–7.7全部必要。codec enc/dec compositions是dec1∘rho2∘enc1不是rho1∘rho2；角色Func exposed、approximate_by显式改数值、sever离线pipeline产物由caller正确提供。roundtriplaw encdecenc=enc可选，浮字段数值等而非bit equality；law成立不证近原值/质量，zeroencoder也满足，bounds独立。lossylossy组合不自动继承law；scheduler实数恒等仍会改floatround/overflow/NaN（有finite/normal-range/nooverflow前提），compiler全程序该性质未形式证明。

compiler仅types/ranges/derived symbolicmatch与integerinterval等buildchecks；roundtrip/bounds/bytes/kernels为测试或手工证明的各层，bound非自动推断验证。TrustedInverse/unsafeaccum/severbuffers等用户前提，不抹trusted边界。derived sum消费须匹配decoded公式、cast exact、后面不得再损失其依赖，beta仍用户/test义务。

§6.3具体q8_1：GGML先按未roundedscale求sum，再将scale存f16，故相同decodedblock可有不同sum、reencode约25–27% normallydrawn blocks变。作者先roundscale再derive sum，故这个缓存sum来自实际storedscale/integers；quantizationerror大于差异，推理几乎不变，只一致性修正不是已证质量bug；GGML未承诺roundtrip，双方互读有 weakerbound，不宣格式不可兼容或普遍GGML错。未核代码/自主复现。

性能作者M3Max vsGGML.26/Kleidi1.24，Llama3-8B四projection shapes/M1,8,32,512、1/10threads；预量化weights/quantizedacts不计encode，f32activation encode计时；5–15interleavedround取median且lowcase rerun取min（选择性protocol保）。layout在其他三shape选；不把每case最好layout诊断当主结果。format-specific91%≥.95、median1.13；fallback2.36GEMM主要baselinevecdotloop，与fastestAccelerate另算后1.96且512prefill可更慢。Metal每16multiply同步/launch差异，改同步口径match84.9；x86w5-2455X/1,12threads/WSL2不同protocol、83.5match median1.23不能拼统一benchmark。kernel非LLMinference/服务SLO；code4304sloc未含全部Halide15424/test/threadpool等，不宣全栈几倍少代码。31formats/staticblocks/手选codec，动态尺寸未支持。正确性3118 authorchecks/11format exhaustive只编译codec域，mxfp4非finite/q8_1 deliberatebyteexceptions/gridexternalencoders边界保。

Books作者实际读Ch49 1694–1742完整低bit定义/粒度calibration/QDQ/执行成本及两侧。通用format/stage/kernel/E2E分责已覆；但“派生metadata应按最终stored值计算、可选roundtrip与近似误差独立”在这段未表达，可能仅此真实一致性差额小段。standard先交same sole，后续精确PRE只围该差额，不为全部Halide框架加介绍。

R32 standard已过；作者拟唯一Ch49窄一段放在“DQ得到网格近似/ONNX与TensorRT量化方案”完整段后、INT4手算例子前，逐字PRE：

> 编码中缓存的派生字段还应以实际存下来的值为参照，而不是混用舍入前的中间量。例如block同时存量化整数、FP16 scale与供affine点积使用的sum时，先用未舍入scale求sum、再将scale舍入存储，可能使两份解码值相同的block携带不同sum。[一条可组合codec分支](https://arxiv.org/html/2611.17526v1#S6.SS3)将scale先落到存储格式，再从stored scale与整数派生sum，并把“解码再编码保持编码”作为可选一致性检查；这项law与误差界独立，恒零codec也能满足，失败也不自动表示推理质量变坏或原格式违反其承诺。派生公式、各次舍入、字段消费位置与允许输入域须共同绑定，换layout/排程不能无条件沿用数值或bit级等价；符号匹配、范围分析与测试各有信任前提，用户声明的bound仍要核验。编码制备、元数据读写与目标kernel回归均付费，契约或兼容性不明时，保原格式与独立解码/点积对照，不由一次round-trip通过批准准确率、任意重排或服务加速。<!-- source-family:SF-2026-ARXIV-2611-17526 -->

本人note拟：`SF-2026-ARXIV-2611-17526` — Daily2026-11-17窗Nov16，6标准必要/R32，exactv1 §3/6/7；仅stored-value派生metadata与可选roundtrip-v-error独立接口差额深入，保GGML未承诺law/一致性非accuracybug、build/test/assumed、kernel非inference/计时反侧与全费。未核代码或复现；PRE/SAVE/selfread/actualPOST据本日真实后到。没有在其他owner重复codec框架。
