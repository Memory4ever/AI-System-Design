# 08-13 后批：独立必要证据与 Books 写前复核

复核者：主会话（非 08-13 作者）。只核新增五项及对应的原证、三处实际 owner 和[提案](BOOKS_PRE_20261123.md)。未重读首六家族、撤回或与写前无关的附件；不签日级或写后。

- **AdaptMix / Ch11：通过。** [v1 §3.4、§4.3、附录 A.3 与 Tables 5–6](https://arxiv.org/html/2508.06533v1)明示预算折算为字符、用上一轮切分观测平滑更新下一轮的语言采样，早期以每轮最佳语种作参照的反侧与固定参照分开。正文称总体最低 PPL，但 Table 6 的平均值是 AdaptMix 104.28、UniMix 103.39；Table 5 两者平均 1.97（表格精度），Malayalam 改善而 Punjabi 有反退。文中最高层榜单不是该对照。实际 [Ch11](../../../../../books/part-02-model/11-tokenizer.md#多语言中的隐藏不公平)已经定义曝光比例和评价权重，新增是闭环改变离线训练采样，不用新例子替代该主线。拟文保持多个回合都计费、按语种回归，并补 exact-v1 链接。
- **BinaryLLM / Ch28：通过。** [v1 §§3.2–3.3，式 4–6/推理路径](https://arxiv.org/html/2508.06974v1#S3)的归一化 tanh 在训练前向趋硬，反向使用同一个变换的导数；推理另改为 Sign 并合并尺度。Table 4 的直接一位 vs 渐进臂与 Table 3 的 FP16 基线分开，均不授等质量、单因素收敛或部署净速。实际 [Ch28](../../../../../books/part-04-training-system/28-pretraining.md) 的 MSQ 邻段选择相邻离散位宽；保留该既有分支，这里只加软前向和匹配导数的过渡，不把整个训练格式与 kernel 绑定。
- **Semantic Caching / Ch45：通过。** [v1 §II、V-A/B、§VI Fig. 2](https://arxiv.org/html/2508.07675v1#S5)把当次新生成作为取得 serving cost 的条件，缓存代答仍计请求到达事件；换缓存新增项须查询，有独立 switching cost。固定近似缓存的 hindsight 比较不保证业务正确性，距离/长度是合成代理。实际 [Ch45](../../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md)上一段讨论全流错误与抽样验证，本处补“观测因执行选择而缺失、缓存重填有代价”，不改风险门、身份或 KV 所有权。拟文保持“在作者模型中”为限定，不把真实批次的各项成本必然可逐请求归因；不采 Fig. 2 的 headline，使用 HTML 官方图锚替失效本地图片。
- **06753，仅报告：通过。** [v1 §III、IV-B/C](https://arxiv.org/html/2508.06753v1)实核 CPU 解包与 INT8 VNNI FMA 的布局因果；ARL 2.2×/1.7×是不同位宽和 dummy 权重的 1B/8B、batch 1、128 输出，不是相同质量或平台迁移。Ch44 的权重读取到低精度消费原则不需再复写。
- **07375，仅报告：通过。** [v1 §III/IV](https://arxiv.org/html/2508.07375v1)保留 Fisher 同架构的训练策略对照、30 秒提示和 90 秒离线续段；转录 judge 与 Candor 的话轮统计不代在线轮次/打断、首包或人评。Ch23 声学条件职责不因该局部对照改变。
