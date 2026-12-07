# 2024-11-09 Daily · 发现证据

窗口为北京时间 2024-11-08 自然日；复跑核查日期 2026-12-02（+08:00）。仅本日，不使用 Catchup 或历史 Weekly 反推候选。

## arXiv：单日原始列表与停止点

[官方 CS 当日公告档案](https://web.archive.org/web/20241108024618id_/https://arxiv.org/list/cs/new)捕获时间 `2024-11-08 02:46:18 GMT`（北京时间 11-08 10:46:18），页眉 `Showing new listings for Friday, 8 November 2024`。GET 先观察到临时文件只写了 946,176 bytes（截在 `2411.04933` 中），遂核对 `HEAD` 的 `Content-Length=1962378`、试取同一快照 `946176–1599999` 和 `1600000–1962377`（均有相符的 `206 Content-Range` 与 `Memento-Datetime`）。之后完整 GET 自身已到齐；最终用单个实际 1,962,378-byte 响应，不叠加 Range。SHA-256 `ad935593aca4735cccf3d4134d34929b3519c30880711b3122d6ad3fdcb9ac19`。按完整 `<dt>`/`<dd>` 实际分段数得 362 新投、64 交叉、244 修订、共 670 个不同 ID；各段末项依次为 `2411.05007`、`2411.04979`、`2411.03217`，最后的 `</dl>`、页脚及 `</html>` 存在。670 是榜页宽索引条目数，不是主线摘要、候选或本日全球首次公开数。

在该单页按标题/类别路由：语言模型/Transformer、训练配比/持续和后训练、表示/长上下文、Agent 搜索与工具、事实性/评估（`cs.CL/LG/AI/IR/MA`）；多模态 tokenization、生成、视频动力学、World Model、动作/本体条件（`cs.CV/RO`）；低精度/旁路、存储/调度、speculation、kernel/GPU 及运行时（`cs.DC/AR/PL/OS/PF`）；再补浏览在同一截面的机制式标题，尤其是未带 LLM 等常见术语的去重、控制分支和有界统计方法，核与 ROADMAP 的实际关系。查询为本地标题/类别及语义补检，停止于该页三个实收区段，主题模糊材料读原始完整题摘；不为宽索引里所有标题开处置任务。修订只核有实质证据或纠错信号的当前精确版本/与公开旧版本的最小定点差，不用现代最新版冒充窗内版本。

本页 `v1` 可支持 arXiv 当日公告，不把 v1 页脚的 11-06/07 提交日期改写成公告日。公告为 [arXiv 官方规则](https://info.arxiv.org/help/availability.html)的前一纽约当地晚间时段，捕获时间和页眉均落北京时间 11-08；早期同核心正文线索单独看。`2411.04468` Magentic-One 的 [Microsoft Research 11-04 公告](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/)当日已给出同名报告和开源实现，11-08 arXiv 同核心不是新事件；不据此声称窗外已经审过。

## 首批独立校准

作者提交 `2411.04257`、`2411.04434`、`2411.04448`、`2411.04331` 及 arXiv SQL routing、OpenAI 运营更新、Meta hackathon 三个不同排除样本；协调者核准案。收敛点：membership 不是重复 pair；跨任务可迁移的是拟合方法而非指数；梯度层位不等于已更新事实；机器人需看自体干扰对照。对未变化理由不重复 PRE，后续候选仍逐项独立复核。

## 初筛及来源复查边界

| 原始线索 | 实际初筛理由 |
| --- | --- |
| [2411.04319](https://arxiv.org/abs/2411.04319v1) Text-to-SQL routing | 完整题摘：分数/分类路由选择既有强弱模型；仅 BIRD 的准确-成本曲线，没有可迁移路由条件或系统对照。 |
| [OpenAI 选举更新](https://openai.com/index/how-openai-is-approaching-2024-worldwide-elections/) 11-08 小节 | 描述引导到官方信息源和拒绝请求的运营统计；无部署分母、漏报对照、检测机制或新安全契约，不用次数当防护效果。 |
| [Meta Llama hackathon](https://ai.meta.com/blog/llama-hackathon-india/) 11-08 | 应用集合、活动展示；端上语音和压缩条目无可核方法或资源/质量对照，不把应用叙述当部署机制。 |
| [2411.04368](https://arxiv.org/abs/2411.04368v1) SimpleQA | 题摘的三态评分与原文引导的 [10-30 OpenAI 启动页](https://openai.com/index/introducing-simpleqa/)同核，且首发页已指向技术稿；本日 arXiv 入榜不是新公开。 |
| [2411.04406](https://arxiv.org/html/2411.04406v1) VQ-KD | 技术准入本身满足：像素对特征监督和可预测性确有反例。核 [OpenReview 官方目录](https://api2.openreview.net/notes/search?term=Image%20Understanding%20Makes%20for%20A%20Good%20Tokenizer&content=title&limit=7) `RMmgu49lwn`（`NeurIPS.cc/2024/Conference`、`odate=2024-11-06T06:17:36.095Z`），早稿已含教师特征→图像码、4.10 FID 与聚类复用，同核心非本窗首公开。 |
| [2411.04168](https://arxiv.org/abs/2411.04168v1) DiMSUM | 题摘的 DWT 频带、空间/频域融合与全局 Transformer 是可迁移机制线索；[OpenReview 官方目录](https://api2.openreview.net/notes/search?term=DiMSUM%20Diffusion%20Mamba&content=title&limit=7) NeurIPS 根 `KqbLzSIXkm` 已载同核，`odate=2024-11-06T06:19:19.105Z`，本窗不重列。 |
| [2411.05007](https://arxiv.org/html/2411.05007v1) SVDQuant | 本日首现 arXiv 而非全球首公开：[OpenReview 官方目录](https://api2.openreview.net/notes/search?term=SVDQuant%20Absorbing%20Outliers&content=title&limit=7) `vWR3KuiQur`、`ICLR.cc/2025/Conference`、`odate=1728008565725` = `2024-10-04T02:22:45.725Z`，对应 10-04 北京日；同一低秩吸收 outliers、低比特 residual 并融合执行。本窗只保留有日期歧义的单独工件线索；不以当前 README 替代 2024 artifact。 |
| [2411.04677](https://arxiv.org/abs/2411.04677v1) Lightning IR | 题摘仅把既有训练、索引、查询和重排包装为可扩展接口；未披露影响扩规模判断的额外约束或可比系统对照。 |
| [2411.04679](https://arxiv.org/abs/2411.04679v1) CaPo | 题摘是协商元计划再按观察讨论、更新；未指明跨 agent 状态、一致性或各组件的失效条件，暂不把任务完成率当新的执行契约。 |
| CS 系统题名补检 | `cs.DC` 拿到 SuffixDecoding 的可迁移机制；`cs.PL` 拿到 OpenCoder 数据声明；`cs.IR` 单阶段排序/普通检索的标题用于要不要扩大到 RAG 评估，像 M3DocRAG 需有图证据或索引代价的对照才纳入；`cs.AR` 的量子设施等标题明显不属模型运行。 |
| 科学应用与用户暂停范围 | 纯科学应用只做范围排除；不查腾讯混元及与其不可分材料，也不打开/替代查询指定 Google/OpenReview 家族 `FDruZlKWUb`。无安全绕过、攻击复现或生物双用操作证据进入报告。 |

版本定点：`2405.04304v4→v5` 的 Appendix D.2/G 及新增非零温表、`2411.02603v2→v3` 的 §3.2/附录定理、`2409.18057v1→v2` 的 Appendix §8.4/Table 5 逐项核实际变化，故进入候选表，不重复评分。`2411.02397v1→v2`（AdaCache）比较 §3–5 的方法、D/MoReg 与评价表一致，虽是主线素材，本窗无方法/证据增量。重排稿的站内版本号不构成强制深挖信号。上述比较基于精确 arXiv HTML 的正文、表与显著修订信号，不等所有附录逐字核验。

固定来源用 `after:2024-11-07 before:2024-11-10`、`"November 8, 2024"`、`2024 November/2024 年 11 月`＋官方域名分开定位日期，以官方发布页为判断；词组按各源为 `model/research/training/inference/multimodal`、`Claude/agent/reliability`、`Qwen Coder`、`DeepSeek V2.5`、`Kimi context caching`、`GLM/Voice/CogVideo`、`Seed foundation/generation`、`ERNIE/iRAG`、`MiMo`、`MiniMax abab/video`。直接找到可用 changelog 的只看本窗及相邻日期；当前动态目录无法给出连续历史段的如实列于日报 §2/§5。未扫描每周组，也没有因历史背景开放所有会议和运行时的 releases；本日实际触发的定点会议核对、作者补充与工件时点见 §2 与上表。
