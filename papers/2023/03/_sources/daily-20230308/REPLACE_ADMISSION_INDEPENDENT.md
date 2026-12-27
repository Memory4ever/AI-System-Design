# 2023-03-08 Daily：具名更版与补充的独立复核

复核人：当前对话主执行，非作者。只核北京时间 2023-03-07 的实际公告与具名确版。复用首批的原榜身份验证，不按所有 948 条建立扩大队列。

- **#356 xCodeEval v1 准入。** 实读 [§3.1](https://arxiv.org/html/2303.03004v1#S3.SS1) 与 [Table 4](https://arxiv.org/html/2303.03004v1#S5.T4)，确实不只是主张：同输入下单元测试输出和编译／运行环境分列，synthesis 表给 11 语言、5,545,785 训练程序、验证/测试的 108/979 是题目描述，不乘以语言数。`pass@k` 的 `k` 亦是生成预算；不能推任意输入的形式等价。不取、不运行样例程序；限普通功能评价。
- **#668 LIMPQ v5 准入。** [v4 Table 3](https://arxiv.org/html/2203.08368v4#S4.T3) 对 [v5 Table 3](https://arxiv.org/html/2203.08368v5#S4.T3)：DiffQ 新行的 W 混合、A=32，量化/全精度 76.3/77.1，权重大小倍率 11.1；LQ-Net 的全精度 70.3→76.0、量化 74.2 不变，HAWQ 7.99→7.96 MB。作者方案仍 3MP/4MP、76.9/77.5，不能据其它不同 baseline 把质量差或压缩当作实测速度。
- **#765 U-ViT v3 准入。** [v3 Table 3](https://arxiv.org/html/2209.12152v3#S5.T3) 实加同 ImageNet-256 checkpoint 的 DPM-Solver 步数；200K 训练步、4/10/20 步 FID 16.48/3.87/2.91，500K 的横向比较另有训练预算。原骨干与 [v2](https://arxiv.org/html/2209.12152v2)已有的 patch/skip 设计不重报；指标不能替真实请求时钟。
- **#877 CoH v5 准入。** [v4 Table 4](https://arxiv.org/html/2302.02676v4#S4.T4) 的默认 `HF Diversity=20` 到 [v5 同表](https://arxiv.org/html/2302.02676v5#S4.T4) 的 `HF Number=all`，两列 26.90/78.8 未改变。受影响的是可复现输入范围，加 v5 附录的反馈模板与实现入口，不是新收益或同预算重新训练的证据。
- **#903 Hyena v2 准入。** [v2 Table 4.7](https://arxiv.org/html/2302.10866v2#S4.T7) 对 [v1](https://arxiv.org/html/2302.10866v1#S4.T7) 增 8×8 patch / 1024 序列，ViT 80.0 与 Hyena-ViT 79.8，约 87/88M；旧 78.5/78.5 现标 16×16 / 196。只采新工作点的受限质量，不从更长序列推出容量、速度或新长卷积。
- **影响性排除。** #826 [SDDM v2 Tables 3/6](https://arxiv.org/html/2211.16750v2#A3.T6) 同 CIFAR-10 FID/IS；附表 2spirals Masked+Analytical 0.1431→0.143 是与表精度相符的末位改写，不推重新实验。#841 [Img2Prompt v2 Table 2](https://arxiv.org/html/2212.10846v2#S4.T2) 确实将 OK-VQA 表头 val 改 test，同对照值并未新跑；只在旧表被引用作分割声明时用新版改正，不为该版重报结果。#885 CEIL 的 63 个规范化行及图表块同、#921 Plain Point 的 144 块同、#943 EcoTTA 的 App. A Table 8 墙钟与内存同而引用号变；不认第二个首次事件。#656 保留原公告身份，不取受限流程，不作技术采用；如取得独立合规的聚合证据，按记录只重开具名差额。
- **Google USM。** [当窗官方博文](https://research.google/blog/universal-speech-model-usm-state-of-the-art-speech-ai-for-100-languages/)新添申请研究访问入口，技术报告及已有评价前窗公开。它不是无审批开放发布、通用接口或新论文对照；放来源闭合而非以普通宣传再入一篇，若有本窗技术状态变更的原始条款再复查。
