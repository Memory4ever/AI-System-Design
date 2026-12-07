# 2025-03-26 Daily：首批正式证据

八项均已经[独立准入](INDEPENDENT.md#首批可推进项)。本文件是作者对北京时间 03-25 原榜精确 v1／官方初版的正式证据及 Books 比差，不是复核签收；尚未变更 Books。

## 训练目标与 KV 状态的取舍

- **#64 [Curriculum Extraction](https://arxiv.org/html/2503.17494v1#S3)，6，标准。** §3 训练分段目标使用最终 teacher 的层表示，经固定随机映射对齐宽度并分阶段打开更多 student 层；不要求保存中间 teacher checkpoint，也不建立从稀疏 parity 到通用网络的收敛保证。§4.3 Fig. 3a 的 MLP 到百万步时渐进 checkpoint 方法略胜；5×10⁵ 切换点与 Transformer Fig. 3b 的 10⁵ 不同。§5 BERT masked prediction 区分合成 PCFG 与 Wikipedia；语言任务最终真词监督不能描述成全程匹配 teacher logits。Fig. 4b 6000 步和 2700 课程步的比较支持特定配比，不把全部样本、teacher 训练、提取和最终负载视作等耗。Ch29 已比对隐藏目标与最终任务、固定随机投影及另一种阶段蒸馏；本例分层启用与算法结果不替换其通用合同，拟仅报告。
- **#270 [WindowKV](https://arxiv.org/html/2503.17922v1#S3)，6，标准。** §§2–3 把保留位置变成连续 token 窗；逐组共享的是选择索引，各层仍有自己的 KV，窗口聚合可减少孤立位置也会遗漏短证据。Table 1 的精度随任务和预算变化；Table 2 是 Llama3-8B-Instruct，输入 7,950、输出 242 tokens，vanilla 764 tok/s、WindowKV 894、加 classifier 881；按对应 1.31/1.12/1.14 ms/token，不等服务 TTFT 或并发 SLO。附件 Table 3 改共享层数有退化，比例也不是整卡显存。实际 Ch45 的既有共享选择仍按层读自己 KV；已有覆盖。
- **#624 [Oaken](https://arxiv.org/html/2503.18599v1)，7，深入。** §4 把校准 outlier 阈值与在线 per-token scale 分开，group-shift 承担极端值的编码，同时让稀疏索引／值复用 dense 槽。§5 还需要片上量化器、内存映射和 token-level 调度，这不是单独换 KV bitwidth。§6 A100 是 GPU 参照，Oaken-LPDDR/HBM 的整体路径是扩展模拟器，另有 GPU 上对量化算法的分段计时；不能混为实售加速器实测。Table 2 作者汇总比 FP16 平均低 0.87%，比 KVQuant/KIVI 略低；更大 batch 下容量瓶颈和小 batch 的 HBM 结果不同，压缩元数据、profiling、硬件面积和功耗模型均付费。Ch45/Ch54 已分别说明编码与消费、驻留与工作负载，暂仅保本复合器件分支，不用模拟跨硬件倍率写 Book。
- **#704 [BitDecoding](https://arxiv.org/html/2503.18773v1#S4)，7，深入。** §§3–4 是读写共同约定：按 Tensor Core tile 打包、warp 并行解包/反量化，安排 load、dequant、MMA 的细粒流水；位宽压缩不能替代尺度读取、layout 和重叠，也非 Tensor Core 直接按所存两位算。§5.2 的 A100 比较分 Llama-2-7B MHA 与 Llama3.1-8B GQA；Figure 13 的 128K batch-one 与容量上限时批量吞吐不共用分母，KIVI OOM 不是零速度。Table 3 的融合打包是局部毫秒而非用户级净延迟，低位任务质量仍需独立验收。Ch49 已讲面向消费端的 KV 码位/scale 布局、解包与 MMA 费用；已有覆盖，不据此改框架版本或性能承诺。
- **#759 [xKV](https://arxiv.org/html/2503.18893v1#S4)，7，深入。** §4 的每个层组在 Prefill 以当前 prompt 的实际 K 和 V 各自拟合共享 token 轴基、保存每层独立系数；Decode 乘回历史 K/V，当前新增 K/V 默认不压，不能和只共享索引、同份 KV 或固定离线投影混称。64K RULER Table 1 在 Llama-3.1-8B：原 KV 92.0、同 2.5× 单层 SVD 90.7、xKV-2 91.4；细轴 FWE 84.7→80.6 仍退。没有完整系统速度验证（§6），Prefill SVD、一次次重构、工作区峰值和新 token 累积都需计费。Ch45 已有 context-dependent 拟合、跨层低秩 Key 和 decode 恢复成本；此稿确给 K/V 侧独立的联合近似质量对照，但未改变读端费用或足以要求改现行原则，拟仅报告，不补压缩倍率即性能的承诺。

## 动作条件和生成

- **#776 [AdaWorld](https://arxiv.org/html/2503.18938v1#S2)，7，深入。** §§2.1–2.3 两帧编码低维随机 latent，以前帧与 latent 重建后帧，再拿 latent 条件化世界模型；分布瓶颈只鼓励表达变化，并不保证动作唯一、上下文不泄露或因果可识别。少量带标签示范的均值初始化再适配而非把潜码当设备指令。表 2 同三环境下均 800 步/每个动作 100 样本，Minecraft PSNR 21.59 得与离散基线 21.33 比，LPIPS .457 与 .465；表 3 平均成功率从无微调 44.83% 到微调 56.67%，Jumper 却从 68.00% 到 58.67%。合成 / 游戏结果非真实动作校准，不是实时（§5）；数据、条件解码及搜索成本另算。实际 Ch25 已把无标签变化码、真实控制变量同一化前的适配和独立验收分开；已有覆盖。
- **#782 [Aether](https://arxiv.org/html/2503.18945v1#S3)，6，标准。** §§3.1–3.4 对已有 CogVideoX-5B-I2V 后训练，将颜色、深度、相机 raymap 设成共同生成载荷，用条件配置区分重建、相机控制视频、目标条件视觉路径。重建深度不是未经对齐的绝对米制；相机轨迹可作为输入或生成对象，不代表机器人 API。§5 Tables 5–6 的深度消融改善若干像素和画质读数，也有动态程度总体 96.15→95.19；不以 VBench 整体代真实环境闭环成功。权重继承、后训练的合成域、条件可用性和多路去噪费用分开。Ch25 已把相机 pose / 深度 / 视觉轨迹与度量控制分责，仅留这个联合输出接口局部对照。
- **[OpenAI 4o 原生图像](https://openai.com/index/introducing-4o-image-generation/)，6，安全约束局部加深。** 当次初发系统卡 §§1–2.3 只支持把原生 AR 与 DALL·E diffusion 区分、以及调用前聊天端拒绝、生成器输入、输出三层门；能测试的是部分门控组合在原离线评价的 `not_unsafe`／`not_overrefuse` 两端点，不能分别归因、推出编码器/推理配置或生产保证。产品视觉示例非独立统一评测，额外门控仍增加评判和误拒成本。实际 Ch24 区分生成目标和表示、已有安全评估章独立边界；本家族仅报告，不扩展攻击/规避材料。
