# 2023-12-05 Daily：首批原件与 Books 核对

复核者：主对话，非当日作者。北京时间来源日 2023-12-04 的原榜及身份沿[独立首批准入](CALIBRATION.md)核对；重新取得四篇精确 v1，对照[首批作者证据](EVIDENCE.md)。不签日级验收，不从下载数推导覆盖。

| 原件与范围 | 结论与处置 |
| --- | --- |
| [AMED-Solver v1](https://arxiv.org/html/2312.00094v1#S3) §3.1–3.5/Alg. 1–2/Table 2(a)、4 | 对独立 solver，当前 U-Net bottleneck 与时间输入小网络，选下一次去噪器求值的区间内时刻；另有插件接到既有 solver，训练监督来自较密 teacher，基底冻结。确认同 5 NFE 的 CIFAR-10 unconditional 下 iPNDM 13.59 对 AMED-Plugin 7.14；比较条件含作者的分析首步等协议，不声称只有一个旋钮变化。表中 9 NFE 独立 AMED 3.59 不如 iPNDM 3.17；近二维来自受测轨迹 PCA，不是截断误差普遍为零。NFE 不结算训练、附加前向或请求耗时。`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 网格轴](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展)已分固定网格、实际状态与训练/执行；原件足以校正“所有网格只依赖 schedule”的说法，但该章明确只说“也可以”固定，未作此误读。此日报保留指定基底、低预算窗口及插件收益反转，不增加一般结论。 |
| [DREAM v1](https://arxiv.org/html/2312.00210v1#S3.SS3) §3.2–3.3、Alg. 3、Table 1、App. Table 5 | 第一前向为停止梯度的残差生产者；把残差份额同时加到 noisy 输入和噪声目标，第二前向训练。训练单步代理不等完整采样分布匹配。DIV2K/SR3 的 `p=0` 行是 DRM，不是无 rectification 基线；到 `p=1` 的 PSNR 28.67→28.10，LPIPS 0.189→0.121 是同表不同指标方向。额外前向及不同训练/采样预算不能用迭代数或单个质量指标抵消。Ch24 [训练状态与反向核](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#反向核与训练状态分别约束哪些误差)已有训练状态变化不能当推理采样器变化；本轮保 SR3 定点对照，不作通用 recipe。 |
| [LinguaLinked v1](https://arxiv.org/html/2312.00388v1#S3) §3.2–3.4/§4/Fig. 4(a)/§5 | 对异构 Android CPU 以依赖、资源画像与跨端负载决定分段。1.61× 为同三机（2×Pixel 7 Pro + Cubot X30）、int8 BLOOM-3B 的 assignment 对照；不可混四机 full-precision、多线程或再调整结果。迁移还改变驻留和通信，热衰减/续航未被短测消除。`INFER-SCHEDULING` [Ch56 异构放置](../../../../../books/part-05-inference-system/56-inference-scheduling.md#heterogeneous-offload-必须同时预算-preemption-与-state-transfer)已覆盖边缘模型分段依赖、链路、热状态与退路；它不宣称 LinguaLinked 所用的残差图与书中受测实例相同。仅报告该硬件对照，不加入第二知识 owner。 |
| [SPEC v1](https://arxiv.org/html/2312.00081v1#S3) §3.1–3.3/§4/Table 2/§5.2 | 图->文与文->图各固定查询、在同簇选候选，属性、对象识别与数量看不同分母；相对大小 CLIP T2Iacc 33.4%、随机 33.3%，94.9% 是类别列。合成资产、筛检和局部任务不支持真实场景通用保证或内部因果。Ch23 [全局匹配与消费者](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#全局匹配预测目标与真实消费者)已有双方向与局部属性分验；早期差距作为日报反例，不在书中新增度量名称。 |

未执行原实现或复现实验；其余候选、版本、机构和 §6 独立通过尚待处理。本回执只关闭上述四项的独立定点证据与 Books 判断。
