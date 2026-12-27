# 2023-07-26：后批独立证据核验

复核者：主协调者（非日报作者）。按 §4 核以下 14 项采用主张，首批沿用独立回执。未代替整日来源/排除复核或 Ch36 写后。

- **#95 Prompt Tuning**：[v1 Table 2](https://arxiv.org/pdf/2307.11978v1#page=5) UCF101 噪声档 60.93 对 40.42 与无噪声 73.12/73.02 同一预训 CLIP N-way 测试，不由合成翻转推广任意标注或预训练语义。
- **#389 myQASR**：[v1 Tables 2–4](https://arxiv.org/pdf/2307.12659v1#page=4) 6.6/7.1 和 7.3/7.2 是分组 WER，中位数 vs L1。§3 首选小批目标数据，Table 4 的 32 是受测档并非最大许可，8–128 的反侧支持预算和偏差需重验；Table 3 秒数是校准过程，不是端上加载或解码。
- **#418 CLIP-KD**：[v1 Table 1](https://arxiv.org/pdf/2307.12732v1#page=5) 直接特征蒸馏 34.23、对比 33.11，CC3M 的 masked FD 37.37 可赢普通 FD 37.13。仅局部协议，不宣称蒸馏方式排序跨任务保持。
- **#504 Rating/Preference**：[v1 Thm.1/2/4](https://arxiv.org/pdf/2307.12975v1#page=7) 绝对评分反例与 BTL 偏好的悲观 MLE 有不同数据模型、识别和覆盖，不等同人群 A/B 或 RLHF 全流程的结论。
- **Cross #514 ASR**：[v1 Table 1](https://arxiv.org/pdf/2307.11795v1#page=4) LLaMA-7B 的 80/480/960ms 配 9.7/10.8/11.1 WER，Conformer 可训练参数联动；分开转录与时钟、当前冻结与原语文质量。
- **#790 LMEye**：[v4 Table 1](https://arxiv.org/pdf/2305.03701v4#page=6) 的 61.3/60.2 与细粒度 60.0/61.8 等异向，且不是同底座。新增的是当前版训练/工作点评价，不重收 v3 动态特征。
- **#465 WebAgent**：[v1 Table 2](https://arxiv.org/pdf/2307.12856v1#page=5) 两模块都有 65%/70%，无两模块 10%/20%，还须保留仅摘要在地产的失败。引用限任务规划与窗口摘要的归因，不采用可执行动作实现或将局部成功率变成授权。
- **#111 SPSA**：[v1 Table 1](https://arxiv.org/pdf/2307.12018v1#page=2) 同 FLOPs 的 77.28→78.08 和 1879→1644，原表列名不说明完整可移植运行口径。不签免费算子或替代一般 token 对注意。
- **#502 DFA3D**：[v1 Table 2](https://arxiv.org/pdf/2307.12972v1#page=6) 161.9/3204→5.2/29 是指定算子配置，不是全模型显存或完整检测时钟；分离估计深度与几何真值。
- **#316 TF-ICON**：[v1 Table 2](https://arxiv.org/pdf/2307.12493v1#page=6) COCO 的 LPIPS .073/.363/.069 分别本法、SD uncond、VQAE 参考，所验是重建，不能带给合成区域与语义等价。
- **CodeGeeX2**：实际读 [公开提交的 README](https://github.com/zai-org/CodeGeeX2/blob/956a7c3c5f5433f7ca835b8eaa7d3c6e7d25788a/README_EN.md) 中 600B、RTX 3090/batch 1/长度 2048 的附带口径。识别成仓/文档事件，未推权重日期、部署净收益或量化单因素。
- **#503 Label Variation**：[v1 Table 4](https://arxiv.org/pdf/2307.12973v1#page=7) 英语主题聚合 .596 对最强单体 .588、情感 .495 对 .553，保任务异向、宏 F1、监督与投票对照不同；只报告。
- **#678 DSNO**：[v3 Tables 2/3/7](https://arxiv.org/pdf/2211.13449v3#page=9) CIFAR-10 4.12/3.78 是 L1 vs LPIPS，ImageNet-64 7.83 是另一设置，0.066/0.080 计算不应视作等负载。只收 v3 增量。
- **#904 BoxDiff**：[v2 Table 3](https://arxiv.org/pdf/2307.10816v2#page=8) 的同 GLIGEN 开关 29.7→40.2/.3489→.3511 不能转给其他架构、视觉像素控制或统一端到端费用。
