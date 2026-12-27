# 2023-07-13：首批准入与证据复核

复核者：当前协调对话；不是 07-13 报告作者 McClintock。覆盖 [本日发现与范围](DISCOVERY.md#范围与先公开核对) 首批 10 个 New、1 个 Replace。核对 07-12 公告 / 07-12 北京时间口径，不以原文页眉提交日归属；#243 的早提交不动候选日。已读精确原文的下列机制和判别实验，不据此为余批、机构覆盖、Books 写后或整日报签收。

| 项目 | 独立判断 |
| --- | --- |
| #7 [CSD v1](https://arxiv.org/html/2307.04787v1#S4) | 过。表 1 的帧一致性与编辑、感知指标分立；联合先验优化与单图对照可解释所测差额，不认证真实运动几何。 |
| #58 [PPO v1](https://arxiv.org/pdf/2307.04964v1) | 过。§5/Fig. 9 是多个约束合用的训练稳定性，§6/Fig. 10 的人工和 GPT-4 评分分别解读；支持代理曲线不是独立质量的已有训练边界，不开启代理失效触发方式。 |
| #66 [PowerFusion v1](https://arxiv.org/html/2307.04995v1#S8.SS4) | 过。GIR 控制搬运但重计算经不透明库会封闭跨 kernel 的融合，SAR-DRN 即反例。Ch49 [融合与搬运小节](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合决策与数据搬运可以分层表达)已经写到「连接与重排内部计算」的边界；不单立另一节。若更具体补充，应明确不同于有 manifest 的可链接对象，只限不透明厂商库与该反例，先提交实际拟稿。 |
| #93 [ICL v1](https://arxiv.org/html/2307.05052v1#S4) | 过。288 个测试样本是从 SST-2 **训练集**抽出的长度受限样本，另仅 20 个样本用于 saliency；正文可明确两个人口。不拿被更改的 8-shot 扰动当同配置延伸。 |
| #139 [TIAM v1](https://arxiv.org/html/2307.05134v1#AI) | 过。Fig. 22–24 分对象和给定检测下的属性，检测器误差会选样，不能把条件值当全人口。 |
| #175 [Emu v1](https://arxiv.org/html/2307.05222v1#S2) | 过。共享的是 causal history，不是监督头和解码方式；表 2 各系统非匹配，不能归因给投影或扩散阶段。Ch24 [GIVT](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#真实前缀训练为何仍会遇到自产历史)只直接覆盖连续密度/顺序，若提出改动仅针对模型预测的连续条件与条件像素 renderer 分责，先找同章既有分责再递交拟稿。 |
| #203 [SPP v1](https://arxiv.org/html/2307.05300v1#S4) | 过。同一会话生成角色流程不算独立执行；固定人物对照有早停混杂，系统消息已被观测到影响它。 |
| #238 [OvO v1](https://arxiv.org/html/2307.05435v1#S5) | 过。表 2 的计算是 per-input delta vs concatenation；表 3 比较没有沿袭表 2 名次，不支持通用融合收益。 |
| #243 [AutoDecoding v1](https://arxiv.org/html/2307.05445v1#S4) | 过。表 2 逐项删除，只能比较相应累积对照；表 3 在 CelebV 的 FID 16→32→64 步反而升，不以较多步签通用改善。 |
| #251 [EgoVLPv2 v1](https://arxiv.org/html/2307.05463v1#S4) | 过。表 7 同六层 300.16 vs 437.90 GMACs，按另加融合栈分母约低 31%；双部署口不是端到端线上实验。 |
| #426 [TOAST v2](https://arxiv.org/html/2305.15542v2#S4.SS3) | 过。表 3 Vicuna 的均值与局部反退并存；Vicuna 没有 LoRA 行，训练受评测裁判和 30 问限制。以 [v1](https://arxiv.org/abs/2305.15542v1)核版本身份，仅评新增负载。 |

抽检两个不同范围边界：公告开头疾病预测一组仅预定义医疗问题，不因用注意力转入主线；#57 [DyCL](https://arxiv.org/abs/2307.04963v1)有真正编译边界，不是范围外，但 [05-27 Zenodo 条目](https://zenodo.org/records/7978245) 先于本窗，不能在不比较新增证据前当本窗首发，此区分有效。未对宽榜其余排除行逐项验收；待续批优先抽检 Replace 的修订信号。
