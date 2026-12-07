# QUADS Ch31 精确采用 PRE

身份：2607.15810v1；日期组合在 Jul20；6分，具体数值反证域加深，非全文/全版本。root R6 Source有效，不重新请求来源层。

## 已读证据与采用边界

作者实际读v1 §3.1–3.3/§4.1–4.4、Fig2/3/7/8、Table2：weight QDQ可匹配同版权重；activation在Megatron/SGLang先产生不同中间量。weight-only trainer QAT已避免naive collapse却未补完质量，rollout residual分支再改善。25B-A2.8B、Blackwell、TP2/EP16 trainer、TP2 rollout、GRPO16 responses/global256、prompt3072/output32768、260steps；不外推普适必要充分、不把局部pass@1称统计等价。原严格norm缩差推导忽略误差抵消，Eq17/22及不可消除engine floor均不采用；rollout约16%不当完整RL加速。残差本身还需QDQ、筛选、二次计算与fused kernel，不能叫免费。

## Owner与差额

ROADMAP owner为`TRAIN-RLHF` Ch31。已完整重读PROJECT_CONTEXT/LEARNING_PHILOSOPHY/WRITING_GUIDE、本日State路由；读Ch31数值失配/低精度连续段约1125–1155和Ch30/Ch32开篇交接。现有正文1134解释阶段误差预算，1139–1141解释TRACE两条activation量化路径codeword guidance，尚未解释复制权重的QDQ等值与在线激活先漂移的非对称性，不能仅用主题近似判NC。

拟只在现有2605-20402低精度证据句后、TRACE段“各自减小相对高精度参考的量化误差”之前插入以下两段；不改旧文，不加独立论文标题，不改其他owner。

## 拟正文

低精度 rollout 与训练也不必对每种张量采用对称量化。权重来自同版同步、scale 布局与舍入规则相同时，两端可读取相同的 QDQ 权重；activation 却由各自 engine 在线重算，累加与算子路径已可能产生差异，再应用同一个粗网格也不保证对齐。因此应分别测权重离散化与激活漂移，不能从“训练和推理都用四位”推出同一 behavior policy。

一个[受限 NVFP4 MoE 分支](https://arxiv.org/html/2607.15810v1#S3)在训练端只对权重 fake-quantize、保留 BF16 activation，再由 rollout 对高残差通道增加补偿计算，主乘法仍用 W4A4。它提供按误差来源分责的替代路径，不是一般严格缩差或收敛保证；单一模型的短程对照也不能证明两项设计普遍必要充分。额外量化、残差筛选、数据移动和融合实现都计费，rollout 吞吐改善不等完整 RL 加速。应绑定两端版本、QDQ、实际激活与 logprob，并另验持出任务和完整训练成本；误差、质量或净预算不合时，保留普通同步、FP8 或 BF16 路径，不用更相近的局部张量替策略质量验收。<!-- source-family:SF-2026-ARXIV-2607-15810 -->

## 拟 Review note

QUADS（SF-2026-ARXIV-2607-15810，Experimental）：[exact-v1](https://arxiv.org/html/2607.15810v1) §3.1–3.3/§4.1–4.4、Fig2/3/7/8、Table2。只采用weight/activation两端误差分责的受限分支；Eq17/22一般严格缩差、engine不可消除floor、普遍必要充分和完整RL加速均不采用。单25B MoE/Blackwell/260steps，QAT-only已避collapse，残差另有计算和融合成本；未复现或核代码。

普通待办：root owner/adjacent与窄位PRE → 协调写入 → 作者实际顺读与root POST；本文件不是已整合证明。
