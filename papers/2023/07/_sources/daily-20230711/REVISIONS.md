# 2023-07-11：重要 Replace 与普通修订

北京 2023-07-10。以 [01:16:54Z 原榜](https://web.archive.org/web/20230710011654id_/https://arxiv.org/list/cs/new)与[窗内末榜](https://web.archive.org/web/20230710155454id_/https://arxiv.org/list/cs/new)的同一 Replace 分栏为归属。编号是原榜绝对序号；官方 abs `Submission history` 识别本榜对应的版本，不把 07-06/07-07 的提交时间当公告日期。仅拿确版父子处理具名信号。实际读原版本 HTML 的相关章节、公式/图表、限制，检查表名、数据行和前次已有命题；相同的材料不重复家族评分。

| 原榜/家族 | 此榜确版与父版 | 具名差额和结论 |
| --- | --- | --- |
| #253 Reward-Respecting Subtasks | [v2](https://arxiv.org/html/2202.03466v2)→[v3](https://arxiv.org/html/2202.03466v3#S6)，07-07 05:24:12Z 提交 | **保留。** v2 已有 option-critic/eigenoptions，同类不算新增。v3 §6 Figs. 4–5 增停止奖励 0.1/1/10/100 的短/绕路与值进度对照；A2 单独用诱导策略模拟 rollout，代理/实测不等、裁零和预算局限见正文。 |
| #267 DSI-QG | [v2](https://arxiv.org/html/2206.10128v2)→[v3](https://arxiv.org/html/2206.10128v3)，07-07 04:08:33Z | 关闭。父版 §§3.3、5.2 已有 monoBERT 与多语七路 700→70 过滤；七张表数据相同。v3 解释/相关工作扩展不足以改变检索机制或一个已采结果。 |
| #268 DPT | [v3](https://arxiv.org/html/2208.08340v3)→[v4](https://arxiv.org/html/2208.08340v4)，07-07 04:14:37Z | 关闭。v4 §III-E 的 warm-up 与首 30 epoch/ImageNet 10 条件已在 v3。v4 Table II 同 ViT-B/16 的 11 数据集 16-shot 补了基线行（如 ProDA 81.40）；DPT 83.18、VLP 82.46、VPT 81.57 均不变，新增基线未改最强已列对照，不是新的 warm-up 消融。 |
| #291 ALERT | [v1](https://arxiv.org/html/2212.08286v1)→[v2](https://arxiv.org/html/2212.08286v2#A3)，07-07 17:43:12Z | **保留。** v1 无 ROSCOE；v2 新 Table 3、App. C Tables 10–11 限定格式与长度对链评价的影响。仍不授模板诊断等价事实核验。 |
| #309 Directional Stimulus Prompting | [v2](https://arxiv.org/html/2302.11520v2)→[v3](https://arxiv.org/html/2302.11520v3#S3.SS2)，07-07 01:31:49Z | **保留。** v2 已有 Codex/MultiWOZ 2.0 和 2.1、80/800 对话。v3 §3.2/Table 1 新 ChatGPT 的基座、SFT/SFT+RL 同组而非把整个 prompt 机制当新；旧数和新数不跨模型合并。 |
| #312 Continuous-Time Functional Diffusion | [v1](https://arxiv.org/html/2303.00800v1)→[v2](https://arxiv.org/html/2303.00800v2#S6)，07-07 14:55:53Z | **保留。** v1 §6 已有稀疏/函数示例评估；v2 §6/Table 1/App. E 新 CelebA-64 规模与质量边界，可做具体取舍；记普通 FID 与 FID-CLIP 混列为限制，不重采基础理论。 |
| #340 Embedding API Evaluation | [v1](https://arxiv.org/html/2305.06300v1)→[v2](https://arxiv.org/html/2305.06300v2)，07-06 18:47:02Z | 关闭。两幅 BEIR/MIRACL 表没有改数值，Table 1 仅 `Tóuche`→`Touché`；预算、基线和重新排序的新文字阐述不新建结论。 |
| #341 Open-Domain QA Evaluation | [v2](https://arxiv.org/html/2305.06984v2)→[v3](https://arxiv.org/html/2305.06984v3)，07-06 18:52:08Z | 关闭并记录小纠错。App. A Table 2 的 Contriever+FiD GPT4-eval `Δ=18.3` 补 `+`（64.8−46.5），样本 301、原值、排序及相关系数不变；v2 的排序翻转不能算本次。 |
| #350 Bounded Pragmatic Speakers | [v3](https://arxiv.org/html/2305.17760v3)→[v4](https://arxiv.org/html/2305.17760v4)，07-07 16:21:50Z | 关闭。§5–6 改述双过程类比与结论，核心变分框架和结果不变，无新的受控 RLHF 证据。 |
| #352 Nested Diffusion | [v1](https://arxiv.org/html/2305.19066v1)→[v2](https://arxiv.org/html/2305.19066v2#S4.SS3)，07-07 13:25:39Z | **保留。** [06-01 已验收 v1](../../../06/01/README.md)只定位原早停家族，不重跑。v2 新 §4.3、§5、App. B.3/Table 2、C/Table 3；只取观测条件逆问题内循环的局部保真/感知边界，不用人工选择示例证明普遍提高。 |
| #367 KoLA | [v1](https://arxiv.org/html/2306.09296v1)→[v2](https://arxiv.org/html/2306.09296v2)，07-06 17:25:10Z | 关闭并记录真实纠错。App. A.6/Table 29 的模型结果分组标题 `2-1/2-2`→`2-4/2-5`，行数值与 2-8 不变；不可用旧标题归因模型能力。附录提示措辞变化没有新 benchmark 验证。 |
| #380 Spatial Reasoning/TAMP | [v1](https://arxiv.org/html/2306.17053v1)→[v2](https://arxiv.org/html/2306.17053v2)，07-06 21:06:24Z | 关闭。v2 §III 细化 collocation 后的可行性描述；v1 §V-B 已写筛掉必要物体会无法求解及放宽阈值，实验三表不变；保留 [07-01 v1](../../../07/01/README.md) 的有限结论，不重开。 |
| #384 ROMAN | [v1](https://arxiv.org/html/2307.00125v1)→[v2](https://arxiv.org/html/2307.00125v2)，07-07 17:26:33Z | 关闭。正文章节、121 个段落、25 个 HTML 可读表和已定位的 supplementary 头部对读无设计/证据差额；版本号不能推出新实验。 |
| #394 FOCUS | [v1](https://arxiv.org/html/2307.02427v1)→[v2](https://arxiv.org/html/2307.02427v2)，07-07 13:36:35Z | 关闭。对照 15 个章节头、59 个正文段和两表，唯一正文差异为 §6 资助说明；对象级环境模型不是 v2 新增。 |
| #397 Elastic Decision Transformer | [v1](https://arxiv.org/html/2307.02484v1)→[v2](https://arxiv.org/html/2307.02484v2)，07-07 01:12:55Z | 关闭并隔离归因。§4.2 删除 Locomotion 从零训练字样，App. B.2 的 Atari `GPT-v2` 收窄成 `subset of GPT-2`，原 v1 已写 Atari 初始化。四个结果表没有新运行；不能转述 Locomotion 使用 GPT-2，也不能给新版本签同训练口径或新性能。 |
| #404 Multi-Valued Relations | [v1](https://arxiv.org/html/2307.03122v1)→[v2](https://arxiv.org/html/2307.03122v2)，07-07 07:25:36Z | 关闭。§4 的关系/subject 采样说明增加代码指针，15 表和实证条件未见新差额；不从 PDF 资产大小判定贡献。 |
| #405 IPO-LDM | [v1](https://arxiv.org/html/2307.03177v1)→[v2](https://arxiv.org/html/2307.03177v2)，07-07 04:37:46Z | 关闭。HTML 的 16 个章节头、49 段、5 表对读无内容变化；只按当窗 v2，不拿 2024/2025 版补变化。 |

五个保留项只采用 §4 记载的修订差额。其余十二项没有新增家族；普通元数据和纠错边界留此备查。仅选实际有关的 Replace，不遍历 168 条作者全文或后续版本。未打开受限内容原件，未运行实现，未在任何日或共享 Books 写入。
