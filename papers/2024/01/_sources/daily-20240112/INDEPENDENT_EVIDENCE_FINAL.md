# 2024-01-12 Daily：末八项独立证据及来源追加核查

复核者：本对话主协调者，非作者。北京时间 2024-01-11，同一[原榜](DISCOVERY.md)及[续批准入](INDEPENDENT_SECOND_ADMISSION.md)。实际对照 §3–4 的末八项与确版表、评价和局限。

| 对象 | 结果 |
| --- | --- |
| N8 [DiffSHEG v1](https://arxiv.org/html/2401.04747v1#S4.T1) | 已核对修订后的正文：表 1 的 324.67 与 357.56 是 Holistic FMD，表情列是 FED 331.72 对 369.72。手势多样性 .536/.553、节拍对齐 .914/.917 分别对应不同对照；不能仅取一列替完整音频条件、跨段处理和延迟。只留报告。 |
| N57 [ANGO v1](https://arxiv.org/html/2401.04898v1#S5.T2) | 表 2 总体 1768 题、Level 7 236、Level 2 两题；GPT-4 与人群在最难层和总体不同向。Table 3 Human Acc 60.5594 不是表 2 的 62.54，实读分开；不改 Ch66 普通评估规则。 |
| N123 [xIoD v1](https://arxiv.org/html/2401.05072v1#S6.T3) | 区别内部与外部选难例和解释检查；E 的两方向 77.57/73.23 及消融的损失大小已匹配确版。仅回报指定困难题集的自动打分，不外推全人口。 |
| N161 [Divide and Conquer v1](https://arxiv.org/html/2401.05190v1#S3.T2) | 表 2 的中/低档各方法、可比较的 SC 条件及独立表 6 难题人口有别。保持预算包含第一轮采样、不以选项缩小普遍减错，Ch20 不改。 |
| N185 [PIXART-δ v1](https://arxiv.org/html/2401.05252v1#S3.T2) | 控制支路的逐块连接与 2023 LCM 的既有减步分开；A100 0.5/2.2 秒是异步数的两个具体方案，未证控制分支一项全收益；训练 batch 和原分辨率不可混。仅报告。 |
| N194 [Strange Dataset v1](https://arxiv.org/html/2401.05300v1#S5.T4) | GPT-4 零/少样本 +12.11/+3.68 pp 与 Llama2 −1.58 pp 均在受控改写差额表的指定列；生成与核对另验，不说缺少天下一般语言能力。仅报告。 |
| N199 [Print Debugging v1](https://arxiv.org/html/2401.05319v1#S4.T1) | 仅公开良性算法题的 Medium 25.6/41.0 和 Hard 5.0/5.0，表 2 分开信息消融，不从测评文本提取实际执行方案。Ch80 已说明执行观察不同于自评。 |
| C233 [ANIM-400K v1](https://arxiv.org/html/2401.05314v1#S2.T3) | 表 3 日/英每片句数与每句词数逐列核过；是数据切分统计，不是跨语对齐率，§4 是听评提案。无源素材采用、权利推断或个体生成；仅报告。 |

## 日级来源、排除及实读边界

- 检查真实 arXiv 的 205 New / 28 Cross / 190 Replace 与分层筛选的停止点。主题邻近排除中抽核 N32（无线识别）、N46（专用重建）、N73（MARL 综述）、N85（组合未给可迁移对照）、N138（局部视觉分类），安全 N71 只限身份与范围。复用已对照的 R348/R402、ggml #679 上游与 #727 示例变更，抽检不作全榜正文覆盖。
- 来源复核另发现 [DeepMind Publications 第 7 页](https://deepmind.google/research/publications/page/7/)有 [Cognitive Maps](https://deepmind.google/research/publications/63907/)署期 01-11。其 sole 全文链接实指 [arXiv PDF](https://arxiv.org/pdf/2401.05946.pdf)，现在所见 PDF 首屏 2024-01-12；[v1 提交](https://arxiv.org/abs/2401.05946v1)为 01-11 14:30:30Z，不能拿来证明公开。原 01-12 榜 #248 当日已收 [01-13 的同一原件](../../13/README.md#tdb从离散预测状态到外部规划)，不复跑或挪日。机构署期摘要是已看见的来源线索，缺 01-11 可读的不同公开版/确切时间，不支撑本日报候选全文或改书。只有同窗 PDF 捕获、机构/作者原始公开记录及可绑定版本才重开相应关系。
- 核 FAIR Publications 第 20 页的 01-18→01-09 邻接和 Meta 当日工程访谈类型，与机构日档、可见制品、实际源码分类不同。Seed、Moonshot、智谱、Baidu、MiniMax 的不同缺口按同期范围保留，不从当前页推旧日无发布。Google Research 月博客的已读范围与无法恢复的同期独立论文列表并列，不因 DeepMind 的选集代表全 Google。
