# 05-06 MSG 实际写后交接

作者：Russell。依[独立 PRE](MSG_PRE_INDEPENDENT.md)的最终授权，在 [Ch28 一次 Training Step 的状态流](../../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流)的扩容迁移清单与其固定形状基线段之后、相邻条件性 RMSNorm 例之前新增一段。以 `SF-2023-ARXIV-2305-02869` 唯一标记；两侧原段和后面的 GrowTAS／GrowCLIP 未改。

实际段及原文读回：[v1 Eq.18–21](https://arxiv.org/pdf/2305.02869v1#page=7)在零 mask 时让新增坐标不进入 LayerNorm 统计、用掩码和作分母；[Eq.27](https://arxiv.org/pdf/2305.02869v1#page=8)在零 mask 时绕过新增层。[§4.2.2、§5.1 和 Table 3](https://arxiv.org/pdf/2305.02869v1#page=9)分别给旧参数两阶 AdamW EMA 续接、新参数 EMA 从零开始、每次 5,000 步打开掩码及首两次学习率重设。BERT-base 固定全尺寸／同日程 Net2Net／MSG 的用时为 26h10／14h36／14h32，后两者 RTE 66.3／63.1；没有将主差归给掩码或将初始等价推成后续轨迹与质量保证。

请非作者复核实际章内段落、相邻边界和原表并签 POST。此为作者写后交接，不代实际独立 POST 或整日验收。
