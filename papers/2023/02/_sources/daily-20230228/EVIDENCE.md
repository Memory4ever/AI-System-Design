# 2023-02-28 Daily：作者确版证据

北京 2023-02-27。[同窗发现](DISCOVERY.md)和[独立首批](ADMISSION_COORDINATOR.md)分别记录公告、DOI 与分层筛选。取八条 arXiv v1 和三组旧版/更版原始 HTML。此页不是非作者回执；不访问暂停入口，不下载样本素材。

| 位置 | 对照与结论上限 |
| --- | --- |
| [SoundDesc §3–4 表 1、3](https://arxiv.org/html/2302.12258v1#S3.SS3) | 训练去重保留原测试人口的对照与新 group-filtered 切分不同。受影响子集、按量随机去除及 clean 与 group-filtered 双层分别报告。日期/记录者缺失不分组，仍可能残留。Ch66 约 2769–2775 行已将分组留出和训练血缘明确分开。 |
| [Dynamic-TempLAMA §3.1–3.3、§4 图 3–6](https://arxiv.org/html/2302.12297v1#S3.SS3) | 不变、更新、新增、删除分别组织；删除不能自动视为事实失效。单一词表便于比较，但单 token 与可变长候选的分母、评分机制不同。Ch66 约 2928 行已有重复时序测量与外部世界/模型退化的区分；不足以从差异定位训练数据真相。 |
| [MUX-PLM §3–5 表 1](https://arxiv.org/html/2302.12441v1#S4) | 通过读出分离而非在 batch 轴独立前向；只核普通编码器吞吐与质量，不赋其信息隔离含义。N=10 与 N=2 不是等质量曲线，GLUE dev 汇总口径有限；吞吐不当在线 p99。 |
| [Latent Directions §3、§4 表 1、图 9–11](https://arxiv.org/html/2302.12469v1#S4) | 使用模型定义的局部距离与随机方向、归一化消融；不采图像素材。局部方向和跨样本平均方向区别，结果不能证明独立语义因子或完美几何边界。 |
| [Joint VLA §III-C / §IV-B 表 I](https://arxiv.org/html/2302.12610v1#S4.SS2) | 只采用普通桌面仿真指标和抽象表示分工。联合机制、预训特征和课程的改动不由总成功率单独分解，不复现真实设备。 |
| [Modulating Diffusion §3.2、§4 表 1–2](https://arxiv.org/html/2302.12764v1#S3.SS2) | 相同条件的感知质量与对齐分开。模块介入噪声预测而非直接改最终图像或更新冻结参数；单独的未加条件档不替带条件精度。 |
| [LLM-Augmenter §3 表 1、3–4](https://arxiv.org/html/2302.12813v1#S3) | News Chat 中同 BM25 的反馈效果小于换 gold 证据的差别；gold 是诊断。客服规则/自评 KF1 37.41/37.10 相对 34.07，不当跨场景人评。只采用普通问答与对话结果，付全部生成/评估。 |
| [Automate-CoT §3、表 2、§6.2](https://arxiv.org/html/2302.12822v1#S6.SS2) | 既有标签只过滤最终答案，示例池规模/模板/投票会改输出。数量较少可不如人工示范，不能把增益唯一归给理由质量。 |
| [F-VLM v2 表 10、11](https://arxiv.org/html/2209.15639v2#A2.T10) vs [v1](https://arxiv.org/html/2209.15639v1) | Replace #328，新增表与旧版同编号超参不是同一结果。R50 的 12/36/100 epoch 组合 APr 18.1/18.5/18.6，三组 batch 和 LSJ 不同；名称/近重复规则让 transfer 词表匹配上升但只算词类。正式会版原址未取得可用 PDF，不将 arXiv 比对解释为全渠道首发。 |
| [KiC v2 表 12](https://arxiv.org/html/2210.16433v2#A2.T12) vs [v1](https://arxiv.org/html/2210.16433v1) | Replace #336，应保住 w/o knowledge、plain text、no selector、task adaptive、no generalist 分栏；P3 模板统计和 MMLU 测试不是同种方差。旧表不补回 v1 消融，CB 和 WSC 是采用边界。 |
| [Dynamic ViT v2 §V-B 表 II、图 10–11](https://arxiv.org/html/2212.02687v2#S5.SS2) vs [v1 §II、§VI](https://arxiv.org/html/2212.02687v1#S6) | Replace #352。受测 GPU 配置更新，同样不能把 FLOPs 理解为时间。v2 表 II 展开 A–M，图 11 比较完整 a 和稀疏 g，不是 GPU profiling；跨模型档、HW 与工艺的数字不能等价。只报更版实际方法和结果变化。 |

指定排除：#326 Spotlight v3/v4 的精确 HTML 归一版本图路径与水印后未见正文、表或图题的实质差，未比较图像像素；同机制 Google 旧技术博客不重入。#384 v2 撤回，既不重评分也不供正面证据，不连坐仍在的 v1。#393 的 survey 章节/表变动未给独立比较，不纳。Books 不改；所有已覆盖判断仅限上表所写通用知识，不称书中已有相同实验。
