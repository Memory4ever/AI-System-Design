# 第二批 Books 具体比较与写前正文

当前不写Books，等待root实际PRE/ownership。已重读适用Books背景、哲学、写作指南，ROADMAP owner与相邻交接Ch27/29及Ch60/62；所有旧两肩保留。必要域见NECESSARY_BATCH2。

## 12832：TRAIN-PRETRAINING / Ch28

拟插在现有“逐路径低比特GEMM、token-to-target”两段之后，后肩仍为“逐路径校准还不能把一次operator SNR提升当作完整训练的收益排序”，不替代后续SNR/masterbin机制。前肩原文：

> 选择性低精度对照须保持开启矩阵；现有段落末为“配置未披露完整、质量未达标或异常方向变化时，保留逐路径FP8/BF16与重新校准，不从‘原生4-bit’推断训练更省或旋转recipe普适。”（实际完整两肩由root读正文，不以此摘句代替。）

拟正文两段：

这里的“同一质量目标”也不能只取 token 平均 validation loss。高频、已学会的内容占据大部分评价权重时，较少曝光的事实仍可能学习得更慢；可以在不改变事实集合和数据顺序的配对训练中，另保每项事实的曝光数与独立 recall 曲线，再比较到达相同 recall 所需的曝光，而不把较低 loss 直接解释成知识获得等效。[受限 FP4 预训练对照](https://arxiv.org/html/2611.12832v1)在合成事实及其混合 web text 中观察到这个差额；用较高精度读取已训权重后仍有部分缺口，支持把训练获得与评估时量化分别定位，却不证明所有真实长尾知识都会损失。

因此 precision recipe 要同时验收目标分布上的 loss、曝光受控的稀有支持切片和实际消费者质量；按 loss 寻找参考 checkpoint 会改变训练阶段，不能冒充只改变精度的同预算对照。零均值后向噪声足以产生局部曝光成本，但完整 FP4 的有偏误差、训练历史和非线性 optimizer 不能由这一简化机制包办，增大学习率或末段升精度也不自动修复全部事实。该证据使用小模型、已见模板和软件仿真，不提供原生低比特吞吐；切片构建、全部补训与回归都计费。目标支持或净成本不合时，保留较高精度、原已验 recipe 或独立数据方案，不从 loss parity 批准等知识、固定重采样倍率或生产降本。<!-- source-family:SF-2026-ARXIV-2611-12832 -->

本人末注拟仅保存：Daily2026-11-11/2+2+2=6、exactv1§2–7/9–10、loss-v-exposure目标差额、matchedloss/readout/小模型仿真边界，未核artifact/复现；实际POST仅以本日后到root记录为准，不预签。

## 11739：PLATFORM-KSERVE / Ch61

拟插在原Readiness段落“这些约束来自特定stargz/SOCI版本…不证明所有lazy snapshotter同一故障或曲线”之后，后肩保留下一标题“Desired、Applied与Observed不能压成一个Ready”与原完整reconciliation ledger。尚待root必要层核验，未申请直接写入。

拟正文两段：

即使已把 cache 压力暴露给控制面，现有 actuator 也未必能回收这份 bytes：若 image GC 只认识 runtime image store，驱逐未写缓存的 Pod 不会释放 snapshotter 的独立缓存。一个可选修正是在真正拥有 bytes 的组件内执行 budget，并把 cache 的可选持久化与 caller 的必要读取拆开：已从 registry 获取的完整数据不因缓存写入 ENOSPC 而被否决，未完整的 staging 不提交，下一次读取仍可重新获取。真正的 fetch、源内容或网络失败仍须保留失败语义，不能用“pass-through”掩盖为成功。

[受限 lazy-pulling 修正](https://arxiv.org/html/2611.11739v1)还把非阻塞、可能丢更新的 advisory chunk index 与容量压力分责：index 选择可回收对象，filesystem usage、丢更新估计及必要重扫决定是否继续回收；重启时再接管旧 cache，而不是另开一份账。它增加索引、重扫、refetch、registry egress 与恢复验证成本；所测水位保持依赖专用分区和 headroom，未测到达速率上限，不是任意并发的瞬时硬界。Sentinel 只能诊断所覆盖路径，静态跨实现审计也不等运行时验证；预算或恢复无法闭合时，保 eager/显式物化、较保守 placement 与按组件语义恢复，不由一次 Ready、采样绿灯或更好的 cache 策略签发全模型可读、租户隔离和 SLO。<!-- source-family:SF-2026-ARXIV-2611-11739 -->

本人末注拟只保exactv1 I–VI/VIII、两类经验反例非普遍不可能定理、同AZ/分区headroom/无任意hardbound/源fetch错误/非租户隔离，未核代码或复现；actualPOST只记后到真实记录。
