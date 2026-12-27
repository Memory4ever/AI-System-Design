# 2023-07-18：后批非作者证据与 Books 判断

复核者：主协调（非 07-18 作者）。按当日上下文和 [作者原始记录](DISCOVERY.md#后批版差与恢复) 只查北京时间 07-17 拟入选七项的确版必要页，不重审首批或预签整日。

| 论文 | 独立证据及处置 |
| --- | --- |
| #88 [Safe DreamerV3 v1](https://arxiv.org/pdf/2307.07176v1) | 6 分可保留。§4/Fig.2 分开回报和代价估值，PLAN 计算候选的想象结果，LAG 是不同路线；§6.1 5 seeds / 1M goals / 2M push，§7 明示过度悲观限制。已有覆盖：[Ch25](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md)的「模型评分和真实环境评分分验」和执行前约束/真观察边界；这里是仿真内的局部分工，不增加新的控制承诺。 |
| #130 [Replay to Remember v1](https://arxiv.org/pdf/2307.07280v1#page=10) | 5 分。Table 3 的 3.2/24.5→3.0/18.1 是固定 Whisper-small enc/dec last 6 加 10% 回放；XLSR-53 全层 5.5→5.6→5.9 是新域 SVC 反退，旧域 CV 另列。已有覆盖：[Ch29](../../../../../books/part-04-training-system/29-sft.md#早期回退还要区分暂态欠优化与持续遗忘)独立测旧任务以及按训练阶段解释遗忘，不扩写成推荐哪个层组。 |
| #144 [C3 v1 §§4–5/Table 3](https://arxiv.org/pdf/2307.07306v1) | 5 分。移除自一致性对照是 dev 81.8→80.5；82.3 是 Table 1 的完整系统 test，77.5 是同页 Fig. 6 的坐标刻度，不存在对应 test 消融。Schema 提示与基准执行结果聚合不同。仅报告：窄基准离线对照，不介绍面向生产数据库的自动执行或安全绕过。 |
| #146 [KG-to-NLG v1 Tables 2–3](https://arxiv.org/pdf/2307.07312v1) | 5 分。三元组各条件 490，虚构漏写 13、事实 2；(κ≈.016) 对应众包覆盖判定，作者手标另列。已有覆盖：[Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory) 的「先固定应覆盖哪些事实，再验遗漏与来源」，这里不采传播到其他域的比率。 |
| #254 [Egocentric distillation v1 §4.2–4.3/Table 5](https://arxiv.org/pdf/2307.07483v1) | 6 分。RGB Action 38.3→41.2 是 ground truth 与教师目标组合，弱 Audio 教师反例同章。584.36/140.33 GFLOPs 是文中每新帧输入更新与所测分类的计算估算，不报端到端时延。已有覆盖：[Ch23「输入资格、缺失与派生模态」](../../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#输入资格缺失与派生模态)中训练特权观测不进入部署条件；该表不改一般机制。 |
| #223 [SHIP v1 Table 1/2](https://arxiv.org/pdf/2307.07397v1) | 6 分。CoOp 基/新类 82.69/63.22→80.03/73.69；对固定 CLIP 的新类均值 74.22 仍不是净胜。合成 visual feature 不是天然标注，也不是新增真实图像。仅报告：受训练类划分/生成器限制的局部 trade-off，不据此补普遍未见类配方。 |
| #185 [Mega-TTS 2 v1 Tables 3–4](https://arxiv.org/pdf/2307.07218v1#page=6) | 6 分。Table 3 多条件改变，WER、相似度、韵律独立；Table 4 固定韵律/时长各 50 句、音色 10s，换 ADM 时 MOS-P 4.11→4.00，换 MRTE 时 MOS-S 4.02→3.93。仅报告：认可分轨的生成机制，但实验限单一引擎与语音条件，不能外推无限长度、零额外计算或身份。 |

以上没有授权或需要 Books 写入。#332 仅验原始公式渲染，抽字漏符不计修订；#284 当期 PDF 不含必要方法与实验，若仍无确版则隔离不入候选或 Books。#221 复用首批日期隔离，不再请求已受限入口。机构实际停止点与终结尚由日级复核处理。
