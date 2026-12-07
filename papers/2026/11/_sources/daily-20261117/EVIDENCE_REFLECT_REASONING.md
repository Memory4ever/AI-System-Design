# 2611.17398v1 — standard evidence, Books pending

Alignment with Reflect-Reasoning: Learning How To Follow Principles，exact https://arxiv.org/html/2611.17398v1 / RAW_html_17398.gz，本日Mon16官方身份。准入已核；2+2+2=6标准。实际增量不是泛“反思”：将给定原则下的base回答/KEEP-REVISE/critique/revision纳入单一输出并训练，同时以冻结原base回答约束初稿质量、防通过先写差再修订套利；重新考虑条件原则对齐的训练目标与费用，不声称trace faithful。

作者完整实读§3–6、App8.1–2及8.18必要；未遍历所有principle/prompt附录或代码。5模型7–32B，125/16/16train/test/val原则随机不交；heldout原则仍同源分布，领域finance/medical仅作对齐泛化，不采领域正确性/医学应用结论。英语文本原型，不授多语/agent行动/统一原则优先级（§6未解决priority）。

SFT用gpt4.1作原base回答以外teacher步骤，8–15原则，downsample KEEP为1/3；GRPO每prompt4候选，format/初稿对冻结原base/修订对自身初稿/双赢bonus/组内rank/超512token线性长度罚。AppAlg2明确KEEP无revision reward、revision输记max(-lambda,judge)，双赢2倍指示；KL对冻结SFT而非冻结原base（两参考身份不同）。共享LoRAr16/alpha32，GRPO4GPU/1epoch，模型有不同completion上限，Mistral revision负分为0非默认-.3。未跑实现。

Opus4.8独立模型家族judge，不因此独立真值；human162、每人5比较、总人口/qualified US，只有158项unique majority投影入Fig5。正文Fig5称Tulu，App8.2称Olmo生成，另62/40候选比较与Fig5的158条关系未完全一致，不据这套human图签特定训练模型精确复现；只采主观判断总体支持及身份限制。judge vs majority更偏RR(正文91.3vs85.3)，CIoverlap不是等价/无偏证明。

heldout win最高94.7vsbase/86.9vsRIC；both-revise条件Olmo7B55±5.5/32B58.6±10.7跨50，不叫各模型反思更有效。按both-revise/长度比筛样只能局部排某替代解释，非随机干预。tail violation Qwen对RIC p=.2676不显著，领域更依模型。CAI只Olmo7B/重实现SFT+DPO，不普遍等预算优于所有CAI。self-supervised GRPO仍继承gpt4.1SFTteacher，不能宣无强模型或无distillation。

费用：RR input724/output1424/total2148，RIC2682/805/3487，均值跨model×dataset等权；总token少但output更多、final更长568vs284，不能宣60%token即60%成本/latency。4.9有限directHarmBench prompt下2.5→2.8有反退，7.5→7.5持平，低harmful compliance不授adaptive安全；未展开全攻击代码因为无具体本日安全合同变化。§6明确judge无verifiable groundtruth、trace可rewardhack不faithful；更多原则符合不等真实偏好/价值/意图。

Books拟NC：作者实际完整读Ch31 570–586与700–714的全文及直接交接。现有联合判别/反思段分开回答质量、判别校准、有限轮终局与共同错误；角色RL段明确初解正确/错误critique/最终正确不能共享末端奖，按角色输入前缀绑定GRPO条件；RLBFF原则条件reward及candidate-conditioned reference段不把可换原则/修订相似与真实质量等同。它们已承载本篇可长期采用的“初答与修订分别设比较参照、不能只奖改好幅度/最终得分”的credit链。原文的冻结原base anchor、双赢bonus与原则取样是这个链的受限训练实例，未有去anchor受控消融证明改变既有选择，故不为一套组合奖励的实例硬造gap；不声称现书已含这套exact配方或公式。拟`TRAIN-RLHF` Ch31已有覆盖，无写入；请same sole实际校核此有限NC，不自签通过。
