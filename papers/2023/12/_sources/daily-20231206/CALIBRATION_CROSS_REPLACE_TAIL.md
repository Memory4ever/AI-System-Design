# 2023-12-06：两个 Cross 与四个 Replace 的定点独立核验

主对话对日报作者的具名拟采项复核；不是整日报 §6。榜位与本窗公告依据见 [Cross/Replace 续查](FOLLOWUP_CROSS_REPLACE.md)。原始版本头的提交日期未用作公开日期。

## #598 并行神经视频码流

[v1 §§I.A、III–VI](https://arxiv.org/html/2312.00921v1#S6)：并行子流能独立解码仍需为可变长码流提供入口，也要支付算术编码的结束位。range-tree 压缩入口；双向打包用同一入口定位两条流，并在编码区间允许时共享结束字节。Table II 的随机二值算术编码模拟中，各流独立结束为平均 4.56 位，双向联合结束为 2.77 位，反向流进一步反位序为 1.78 位。Table III/Fig.15 的平均每子流超过约 95/1,200 字节对应低于约 1%/0.1% 相对码率开销，是特定 F+R/RTC 组合的拟合开销，不是 GPU 或视频端到端吞吐；索引解码、分流及统计独立性仍须由具体 codec 决定。建议标准审阅 2 + 1 + 2 = 5，保留神经 codec 实例，不写到 tokenizer 或 LLM runtime。

## #612 t³-VAE

[v1 §§3–4](https://arxiv.org/html/2312.01133v1#S3)：Eq.14–16 同时改变 prior、decoder、encoder 的分布，Eq.18 以 γ-power divergence 得到显式损失，不是把原 ELBO 的 prior 单独换成 t。合成低维尾部、CIFAR100-LT 的不平衡重构以及 CelebA 从替代 t prior 生成分开核验；Table 2(b) 仅支撑在所测不平衡条件下重构 FID 的排序及差距变化，不证明各少数类召回或这部分收益只归因于 prior。Table 3 的 CelebA 生成 FID 50.6 对相近 β-VAE 51.8 是独立的图像生成评价；作者报告其配置的耗时近高斯 VAE，不推大模型或任意分布无成本。建议标准审阅 2 + 1 + 3 = 6，仅报告联合分布和目标设计的一个有限例证；不把一组重构/GAN 型特征评价升级为通用长尾修复。

## R749 Feature Likelihood Score v2 → v3

[v2 §§4.2–4.3](https://arxiv.org/html/2302.04440v2#S4.SS2) Fig.6 已有 CIFAR10 类覆盖与 FLS/Recall 相关 −0.88，Fig.7 以验证数据和训练样本配制。新 [v3 §§4.1.1–4.1.3](https://arxiv.org/html/2302.04440v3#S4.SS1) Figs.5–7 的独立增量，一是固定生成总数 n，用 n/k 个样本及每个的 k−1 个近拷贝对照多样性，不把增加类数和减少重复当同一干预；二是以经过同一变换的真实 PFGM++ 样本为起点，逐步换入训练近拷贝，并比较等样本数 train/test FLS gap 等指标。轻微变换可能改变 FID 排序，FLS 也随特征和变换变化。判重要修订、不重复评分；只报告该指标的干预证据，不宣称检测任意训练记忆、隐私或泛化。

## R801 Chain-of-Knowledge v2 → v3

旧 HTML 访问不稳，改读 [v2 PDF](https://arxiv.org/pdf/2305.13269v2) 与 [v3 正文](https://arxiv.org/html/2305.13269v3#S5)。动态逐步修订和多个外部查询语言已在 v2 §§2、5。HotpotQA 三示例 Table 5 的 29.9/31.8/31.2/34.1 四个工作点完全重复；两人、100 个输出的 Table 7 正确子集 68/4/28、错误子集 44/24/32 也重复。v3 实现说明更细，不足以改变并行/动态修订或人评的判据；在实际比较范围排除，不重计既有家族，不声称两版逐字相同。

## R1018 Calibrated Language Models Must Hallucinate v1 → v2

[v1 §5](https://arxiv.org/html/2311.14648v1#S5) 已有单类事实型下界；[v2 §5.1 Corollary 4](https://arxiv.org/html/2311.14648v2#S5.SS1) 明确扩到 k 个事先定义的 factoid 类型：每类保留各自 missing-fact 估计和 miscalibration 项，逐类以 δ/k 再做 union bound；有限样本/稀疏误差项随 k 变化。对象是 s-sparse regular world 与指定的生成校准，不是置信分数校准、任意幻觉或产品实测。判重要修订、不重复评分；仅报告为何跨类汇总会藏掉下界的不同前提，不把简单并界当作书稿的新机制。

## R1052 Convergence Analysis of Fractional Gradient Descent v1 → v2

[v1 §§5–5.1](https://arxiv.org/html/2311.18426v1#S5) 与 [v2 §§5–5.1](https://arxiv.org/html/2311.18426v2#S5) 的 Thm.14、Cor.17、Thm.18 对照：时变 λ_t 的严格正量改为要求统一正余量 ε，含 t 的收缩因子改写成前后相邻两步的界，不能直接把某一个时刻的因子取 n 次幂来替代不同步的乘积。这改变可用的理论条件，不是 caption typo；只支持指定步长、两次可微且平滑强凸目标。作者两版均注明所给速率至多与普通 GD 一样，不能拿来支持大模型训练提速。判重要修订、不重复评分、仅报告理论适用条件。
