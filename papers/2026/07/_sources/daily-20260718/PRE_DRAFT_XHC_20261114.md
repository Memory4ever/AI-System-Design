# xHC 稀疏写入与全流读取 — 完整PRE草稿

Owner `MODEL-TRANSFORMER-LAYER` Ch17。作者本人 exact-v1 §3/4/5/A必要、Table1已读；当前Ch17 584–677包括multi-stream carry几何与MSAR读取视角段、Ch16收束/Ch18开头已读。当前正文有多流成本/读写分责和single-source多视角读取，但未见“状态容量N不等每层更新k；稀疏写而全读；标量同一out不能凭流数增加新增方向”的窄链。此为潜差额，若实际已有具体承载可NC，不强造I。

精确拟位：Ch17 mHC v1 §3–5链接所在完整段之后、`几何约束之外，多个流是否真能互换，还需要功能干预。`之前，仅以下一短段+唯一末注；两肩不动。此位不涉及Jul21 Ch16/Ch31。

拟主文全文：

流数还应与每层实际更新的流数分开：若各流新增量都只是同一子层输出的标量倍数，增加状态槽并不会在这一步增加写入方向。[受限扩展分支](https://arxiv.org/html/2607.14530v1#S3)在MLP后用因果局部卷积构造多个write-back分量，同时只混合和写入少量active streams，未选流沿用旧state；下一层仍读取全部流，避免刚写入的信息因下次路由未选中而不可见。它以额外卷积、全流router/read、activation与训练配方换容量/更新成本分工，降低的是active residual-map生成项，不是整个block成本与流数无关。跨子层复用routing/pre-map又改变其输入依赖，不能把相对冻结map的精确read correction称为原模型的无损kernel优化；质量、流饥饿或真实预算不合时，保留dense mixing、较少流或标准residual，不由FLOPs/lossfit批准普遍训练加速。

<!-- source-family:SF-2026-ARXIV-2607-14530 -->

唯一末注全文：

- `SF-2026-ARXIV-2607-14530` — Daily2026-07-18补Jul17；exact-v1 §3–5/A与Table1必要，2+2+2=6。仅状态容量N/active写k/dense读及write-back分量差额深入，不把已有MSAR多视角读取或mHC几何复制为新gap。full router/pre仍读NC，O(k³C)只res-map生成；Flash共享entry routing/pre、去Attention mixing和4sub最后mix是结构变化。BF16 state/FP32控制、20轮SK后row clamp不再严格双随机；Muon去GS且mapping AdamW。18B无通信overlap的Flash4仍比mHC多约11%训练开销，1.5/1.19是四点fixed-E拟合，28B BBH反退。tokens/hardware/repeats/Decode-SLO未全披，未核实现/复现；PRE/SAVE/actualPOST以后到事实为准。
