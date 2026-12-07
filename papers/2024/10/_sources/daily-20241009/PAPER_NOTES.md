# 2024-10-09 论文筛选记录

窗口是北京时间 2024-10-08。本文记录代表性的排除、版本纠错和迟到材料，完整正向证据见 [日报](../../09/README.md)。原榜及主题筛选窗口见 [来源证据](SOURCE_EVIDENCE.md#arxiv-日界主题入口和停止位置)。

## New 和 Cross 的边界

- 以 [Tuesday 目标原榜](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new)为全文身份序列。预筛出的主题线索包括原题名无需固定术语也能识别的 N688 HCache、N718 TidalDecode 以及 N809 PrefixQuant。原题名或通用词匹配只是线索，实际选题经方法、对照和范围核准。日级来源不把宽榜转为逐项全文队列。
- N9 Floating-floating point 的算术范围可认，但主要是通用数表示，未安排与 LLM kernel 配置或端到端任务的比较。N52 Speech Language Models 为综述。N94、N95 的时序预测是应用，其余传统视觉识别条目没有本项目基础模型差额。N432 点云张量搜索的结论只及点云重建与算法，不能转移为大模型 reranker 证据。
- N197 的校准观察主要来自 CIFAR、ImageNet 受控 ResNet 分类，未改变本项目已有的训练／输出校准边界。N166 是特定人物个性化的双 LoRA 指导，风格主张与作者评分同源，未给可独立采纳的架构收益。N216 局部标注的动员流程未改多模态训练机制。N449 普通决策环境的记忆策略没有独立改变本项目的训练或模型约束。N565 为领域综述。
- N278、N306 属特定视频合成与姿势任务，当前正文只据样例/作者生成设置测插帧或音画匹配。N786 题名直接提及 SORA，但原稿中的生成观察不足以确认 Sora 内部架构、训练实现或同资源基准。N808 的真实谜题评价只留题集构成线索，缺少影响设计的可重复独立对照。N812 只留宏观数据覆盖边界。
- N65、N66、N286、N307、N312、N367、N637、N707、N722 的题名、范围和当日身份足够停止机制扩展。N368 只采用 §4.1/Fig3 的普通数字 autoencoder 与附录 Table2 的受控读出。N121、N493、N794 和其他软件/工具测量只保常规功能、给定输入和已封闭的评价分工。已识别混元和已明确停止的 OpenReview 原件未访问。
- [Cross #852](https://web.archive.org/web/20241008032104id_/https://arxiv.org/list/cs/new#item852) MindFlayer primary 为 math.OC。作者 [exact v1 元数据](https://arxiv.org/abs/2410.04285v1)列 v1 提交于 10-05 21:11:32Z；历史日程的最早例行公告为 10-08 00:00Z，[精确 DataCite](https://api.datacite.org/dois/10.48550/arXiv.2410.04285) findable 注册 03:39:08Z，二者北京日期同为 10-08，也有本日 cs Cross 佐证。此用法只限定 arXiv 窗口。Cross #814–817 的既有 eess/quant-ph 论文未与本日注册相交，按实际题目与材料角色处理。

## Replacement 纠错与同步

- R1402 [KV-Compress v2](https://arxiv.org/html/2410.00161v2) 与 [v1](https://arxiv.org/html/2410.00161v1) 对读：每个 query head 各有 K/V 原在文字误标 MQA，新稿改回 MHA。Fig5 明示例子 block size 2，表读数只补小数位。move_count、同工作组范围与读写顺序在前件及代码不变。前日报 [10-03](../../03/README.md) 和 Ch47 已据具名 kernel 区分，记录术语纠错，算法不重复采用。
- R1403 的多对象文字混合只是录用说明和排版补充。R1404 [精确 v3](https://arxiv.org/html/2410.00344v3)保同作者文本重叠官方注记及先前 2404.11976 的同核状态，标签和措辞变更没有新一轮实验。R1410 视觉热词的 Whisper 对照 T6、AWGN T4、图像表示消融 T5 已在 v1。R1423 的主采样递推、R1427 EC-DiT、R1428 的理论条件、R1429 的逻辑一致性正文并无独立实质变化。R1435、R1440、R1443、R1448 新稿只确认局部措辞、引用或相同机制的体例差异。
- R1106 SpaceByte 的 byte-level 与子词基线、新页排版和图标说明不重新计。R1107 两版只变细节说明。R1197 mDPO 的条件偏好和原结果已经在前件。R1201 只改窄纠错和引用。R1237 ColPali 的主要视觉检索和原受测表不因更新归档另计。R1239 低带宽训练的改名不变通信路径。R1382、R1389、R1398 正文核旧机制与载物不变。
- R1034 [可行动离散扩散 v3](https://arxiv.org/pdf/2402.14407v3) 对读 v2 PDF，仅少数头部文本差异，普通机器人对照沿用。R1312 的 [symbolic graphics v2](https://arxiv.org/pdf/2408.08313v2) 与 [v1](https://arxiv.org/pdf/2408.08313v1) 已有同型语义一致性、预测熵和反向 SIT 对照，v2 明显补 CAD 推理示例及说明，未采用为独立实测。R1392 的视觉问题分解 v1/v2 PDF 对读，主要数量、分类与问题分解试验相同，Table8 文字标注不单作技术证据。
- R1155 [CycleFormer v4](https://arxiv.org/abs/2405.20042v4) 只核正式撤回及身份。R1125、R1137、R1187、R1229、R1314、R1325、R1431 涉安全主题，只核公开范围和角色。R1405 P99 新图及 R1419 数据比较口径在日报独立采入，既有公开算法或数据身份不重评分。

独立复查补回 R1323 SONICS 的同检测器跨域证据及 R1328 FLORES 的数据版本、修订语料和人数分账。分别对读 v2/v3 和 v1/v2，更新量只覆盖候选中的精确差额；R1323 的防御性评价不采合成或规避方法。

## 终审具名排除与相关前稿

- N551 `2410.04708v1` 的标题与精确摘要存在同题更早 ICLR 线索，已知先前工作同样讨论 predictive coding 稳定性、收敛与扰动条件，未证明本日是首次同核正文或有独立差额。N595 [DAPE V2](https://arxiv.org/html/2410.04798v1#S3.SS3)注明与[较早 DAPE](https://arxiv.org/html/2405.14722v3#S3.SS2)文本重叠，只采用沿 key 轴局部核和保因果掩码的独立对照。N741 [HERO](https://arxiv.org/html/2410.05116v1)本日原榜身份明确，作者所指较早同身份 OpenReview 入口实际出现浏览器验证，停止核对；首公开正文及版本差额仍隔离，重开见日报 §5。
- R896 [`2102.11394v2`](https://arxiv.org/pdf/2102.11394v2) 第 6 页只将评估 checkpoint 选择从最小 validation loss 更正为固定训练步数，局限旧仿真报告，未给该选择对结果影响的独立估计。R920 [Reparo v3](https://arxiv.org/html/2305.14135v3) 对 [v2](https://arxiv.org/html/2305.14135v2)，同一逐帧 codec 与低／中／高丢包的尾部 PSNR 均已存在，v3 重述量尺不记新试验。R1075 [MetaAligner v3](https://arxiv.org/html/2403.17141v3)与 [v2](https://arxiv.org/html/2403.17141v2)的核心目标与良性对照相同，文字与录用标注不记增量。
- R1323 的 [SONICS v3](https://arxiv.org/html/2408.14080v3) 对照 [v2](https://arxiv.org/html/2408.14080v2)；R1328 的 [FLORES v2](https://arxiv.org/html/2409.00626v2) 对照 [v1](https://arxiv.org/html/2409.00626v1)，两项均按原榜号回溯。筛查含明示纠错、安全或撤回项，其余只按区间、主题和理由抽核。
