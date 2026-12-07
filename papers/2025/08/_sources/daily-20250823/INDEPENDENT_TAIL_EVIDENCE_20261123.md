# 08-23 · 九项后批独立证据

复核者：主协调者（非作者）。实际对读日报 §3–4、后批必要证据和下列原件，九项限定采用及仅报告决定通过。此签只覆盖后批证据，不等于来源或整日终稿。

| 项 | 核对与边界 |
| --- | --- |
| [SemToken v1](https://arxiv.org/html/2508.15190v1#S4.SS4) | 表 2 是 Full 17.0/30.4ms、去 AR-budget 18.1/36.2ms；口径限表内。没有足够 LM 消费/KV 等价与整条时钟证据，不写 Ch11。 |
| [Dissecting TIR v1](https://arxiv.org/html/2508.15754v1#S4.SS3) | PAC 式 (2) 的补量取最小与选择低平均成本方向相反；仅采用生成 token 预算曲线和 32B 的 38.31→39.62 小对照，8B 端点不支持印刷增量。没有服务全成本或工具执行结论，不写 Ch44。 |
| [Bayesian nonlinear dynamics v1](https://arxiv.org/html/2508.15345v1#S4) | 共轭递推条件化于状态及接口轨迹，不是把状态本身一并闭式积分；只取抽象估计边界，不取控制方案。稀疏覆盖和未知目标函数挡住可泛化的 Ch25 机制改写。 |
| [GOAT v1](https://arxiv.org/html/2508.15442v1#S4.T1) | 同 RMS 的 baseline→1500S：正文 4.61→0.94、hard 13.72→6.61；RAS 组的 hard 另计。仅中文良性 TTS 分项，不作身份或净时延结论，不写 Ch24。 |
| [MuSeD v1](https://arxiv.org/html/2504.11169v1#S4.T3)→[v2](https://arxiv.org/html/2504.11169v2#S4.T4) | 两版表 3 的列变更不能算模型变化；v2 表 4 同多模态标签组 82→85、82→86.75 是判定定义的配平对照，不是重训。仅报告，不重复评分。 |
| [ERNIE #1165](https://api.github.com/repos/PaddlePaddle/ERNIE/pulls/1165) | GitHub 合并时间 08-22 11:28:32Z、develop、`d3ed32d…`；实际四文件 diff 有 tqdm 导入、跳过阶段不再启动计时器、空 dataset sampler 改为 None。修复范围窄，不据此认证多 rank 精确恢复；Ch35 已有纪律，不写。 |
| [Sorald v1](https://arxiv.org/html/2508.15135v1#S4) | 8,212 原先通过的测试中 1,962 修后失败；实例/静态违规/测试分母不同。只使用防御性功能验收反证，不取操作，也不替 LLM 修复主张，不写 Ch73。 |
| [CARE v1](https://arxiv.org/html/2508.15253v1#S5) | 校验表中 .766/.291，以 .804/.140 同分母相反变化约束泛化；表 4 1.07s→1.19s 含预处理及生成，单 A100、30 token 限制，禁用 FlashAttention。仅防御性总量判断，不写 Ch76。 |
| [SurGE v1](https://arxiv.org/html/2508.15658v1#S6.T2) | 金标引文参与建池，非中性开放时间截断；表 2 覆盖 .0351→.0630 与句级相关 .4870→.4636 有反向变化。只留检索和组织分责，不写 Ch76。 |
