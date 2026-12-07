# 2025-04-18 DFloat11 拟稿：变长权重码并行恢复

只申请 `INFER-GPU-MEMORY` [Ch54](../../../../../books/part-05-inference-system/54-gpu-memory.md#lossless-weight-compression-需要与-gemm-tiling-联合调度)的一个段落，位于“Bit-exact entropy coding”介绍之后、现 NPU 规则化解码分支之前。左段提出解码必须与消费流水匹配；新段解释 GPU 固定读入量何以产生不定的输出量；右段说明设备不适合做变长并行时的替代，二者不合并。依据[非作者实际比差](INDEPENDENT.md#首五正式证据与-books-判断)，未写书。

> 在 GPU 上让多个线程并行读取变长码时，等量的输入字节既不保证落在码字边界，也不保证各线程能解出等量权重。[一个 BF16 无损解码分支](https://arxiv.org/html/2504.11651v1#S3.SS3)为每块存基础输出位置，为每线程存从其分配读入字节到首个有效码字的相对位偏移；第一遍数得本线程的输出量，块内前缀和才能决定各线程在原序列中的输出偏移，第二遍重译并写回 BF16。这里不是每线程已有绝对输出指针，也不是固定宽度解包。两遍解码、块内同步、元数据、暂驻缓冲与重叠失败都要计入内存及执行预算；低批且原权重已驻留时，省存储可能换来更慢的前向，不满足延迟约束则保原格式或其它已验 codec。<!-- source-family:SF-2025-ARXIV-2504-11651 -->

## 作者落盘、待独立写后

按[已通过的窄 PRE](INDEPENDENT.md#dfloat11ch54-单段写前复核)落盘 [Ch54 L330](../../../../../books/part-05-inference-system/54-gpu-memory.md#L330)。实时全章写前 SHA-256 `12b671d45c74a88559062c46e3ec6767d2d03d5c96ee31befba3b2c62d445a4b` （较 PRE 曾变；保之前获得通过的 ActiveFlow 等其它改动），两肩仍逐字等于签时 SHA，确实紧邻，无同家族 marker。写后全章 `8283f4c6dd4f0d2b2ff1f3e5a891a8a3ba1b24b27f23d816f92cd145d15a2f9f`、新增段 `81da21334aeb053af96d7d77b7fa19fc69ea12bcd9035d1a44ccc6f013b89407`，逆移本段及空行恢复写前全章。仅增已签句，没有把 GPU Huffman 写作 ANS/GEMM 融合，左右论证保持不同设备可选分支。`git diff --check HEAD` 的限定书稿路径通过；待非作者按实盘签 POST，暂不计整合或日级。
