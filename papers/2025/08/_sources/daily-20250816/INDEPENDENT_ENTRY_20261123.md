# 08-16 · 首批准入独立复核

复核者：主会话（非日报作者）。仅 2025-08-15 BJT。独立解析 [当期原榜](https://web.archive.org/web/20250815095544id_/https://arxiv.org/list/cs/new)实际正文（本地 `/tmp/a0816-cs.html`），页题 Friday, 15 August 2025，SHA-256 `87080d8d56a4feec68d5e9657b223bf7747b4a9fb71582a6bb5eaa5bdc652375`，458 New、47 Cross、289 Replacement，794 个 ID。按 [作者候选清单](CALIBRATION.md#八项拟入选)点读 6 个榜位、3 个明确范围/贡献反例及 2 个机构官方原件；不签其余公告位置、源覆盖或整日。

- New #67 CFG 对乱序填空需要“是否尚可扩展”的判断，和左到右前缀的单向约束不是同问题；只审特定 parser/表示与可打包代价，不签通用语义正确。
- New #72 Nested-ReFT 的层跳过使行为策略与目标策略架构已不同；v1 的 importance weighting 和实际低方差近似要分开，预算分母覆盖采样、打分和回归，不以 rollout token/s 代整个训练。
- New #133 FMwork 的主贡献是用显式采样误差评测配置精简，不是换一个基准榜或加速引擎。需核密网格人口、最大误差、近似测点及真实评测预算。
- New #211 XQuant 改为持久化层输入并按需生成 K/V，不是换同 KV 压缩比；重投影、旋转、激活暂存、数值、净显存和时延分别核。
- New #404 Video-BLADE 将稀疏掩码进入减步的学生训练，不是将两个离线结果直接相乘；需保同模型、少步、任务质量和全采样成本反例。
- Replacement #672 GLM-4.5V 仅保确切 v3→v4 的评测差额。[精确 v4](https://arxiv.org/html/2507.01006v4) 明列视频 SGLang 与 48,000 输入预算，不能据现行标签推以前论文、各旧表重跑或权重今天首发。不重复评分。
- [Anthropic 官方试验](https://www.anthropic.com/research/end-subset-conversations)：08-15 出版者日期。现在的原件确认终止只阻止原会话续写，用户仍可开新聊天或编辑旧消息开新分支。只核状态作用域和可恢复路径，不取危险案例、具体触发逻辑、复现或有效性声明。
- [ERNIE #1142](https://github.com/PaddlePaddle/ERNIE/pull/1142)：PR 03:31:54Z 创建、06:56:03Z 合入，两者均在本窗；[合入制品](https://github.com/PaddlePaddle/ERNIE/commit/e0cc64c07126e7deb85b5d51bc42cc4eea98dafd)可精确绑定。是分片权重转统一产物及目标 MP degree 的离线工具差额，不是稳态 release 或完整 optimizer 恢复。

八项通过窄准入。#109 的特定 HPC FFT 加速没有本项目可移用的不变量；#424/#447 的有用综述未提交改变项目机制的直接反例。其余日期、正文、Books 和目录保留由本日之后的必要工作验收。没有访问腾讯混元、不用 Catchup、不绕已有拒绝。
