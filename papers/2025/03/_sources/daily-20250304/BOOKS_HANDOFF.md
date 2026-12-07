# 2025-03-04 Daily：交协调者的 Books 取舍

作者只读书稿，不持有写锁。协调者修正后，[Harvey 已于 2026-12-02 11:37 +0800 通过 Ch76 TeleRAG 和 Ch36 ByteScale 两处实际 POST](./INDEPENDENT.md#6-ch76-与-ch36-实际写入-post)。Ch76 只提前搬运数据；由真实 query 确定探测集合，GPU 搜预取覆盖、CPU 搜其余。Ch36 只改变样本的 HDP Attention peers，复用全 HDP communicator，梯度仍按本步全局有效 token 归一。下列是其他窄拟案或已有覆盖，不是日级 A/B 回执。

## 建议优先复核的窄拟案

| 唯一 owner 与可定位位置 | 建议文字及证据边界 |
| --- | --- |
| `TRAIN-RLHF` [Ch31 目标扩展](../../../../../books/part-04-training-system/31-rlhf.md#目标扩展奖励对象参考分布与多样性)，现有「固定 reward 与 reference…exp(reward/beta)」段后 | **序列级终局奖励的指数倾斜不能实现为逐 token 的未正则化平均回报。** 有限时域、确定性 token 转移及固定 reference 下，与同一个 KL 目标一致的 token 级 value 取决于给定 prefix 和候选动作、后续继续按 reference 采样时的终局回报指数矩的对数；即使未正则化均值相同，回报分布也可能给出不同的引导值。这是理想值关系，不要求训练覆盖；从有限 rollout 学它，才需另核探索覆盖、可实现性、价值前向预算和结果对照。假设或成本不满足时，不以未正则化均值代替该目标，保留独立 policy optimization 与外部验证。只补逐步落地的差额；[Q-sharp v1 §2、§4 定理及 §3 反侧](https://arxiv.org/html/2502.20548v1)。 |
| `PLATFORM-EVALUATION-SYSTEM` [Ch66 Conformal Nonconformity](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#重复评分的不确定性可以进入-conformal-nonconformity)，现有「部署的统计单位换了」段后 | **声明被过滤不等于逐条通过事实认证。** 把一条请求及它经过过滤的整组声明作为校准单位；阈值应产生嵌套保留集，继续删除不得增加本定义的事实损失。在校准与未来请求可交换、秩及并列规则正确时，控制的是未来请求损失超容差的边际概率，不是逐声明或逐群体保证。空集可零损失却没有回答效用，因此要并报删减、有效回答率与保留内容；下游合成新增或改写声明须另核，不能继承原集合保证。换生成器、判分器或人群，要重校准或退回 Unknown/人审。[ConfLVLM v1 §3.1–3.2、§4 与限制](https://arxiv.org/html/2502.20560v1)。 |

Harvey §8 已确认两个现文差额及原文边界。以上为按独立意见修过的作者拟句，尚非书稿写入或 POST；交 Ch31/Ch66 的协调 owner 决定取舍。

## 可选来源补证，不另写机制

- **SPD**：撤回原拟写。已读 `TRAIN-TENSOR-PARALLEL` [Ch37 充分统计量末段](../../../../../books/part-04-training-system/37-tensor-parallel.md#consumer-不需要完整-tensor-时只同步充分统计量)（约 297 行）：partial 先被非线性消费会改变函数，现文已有重排、蒸馏、质量不合回原规约，以及不得用局部改进推真实网络收益。SPD 与 DTP 具体近似路径不同，主命题相同；只保显卡互联与敏感性分层的早期证据，不扩写。
- **TetraJet**：撤回原拟写。已读 `TRAIN-PRETRAINING` [Ch28 逐路径精度策略](../../../../../books/part-04-training-system/28-pretraining.md#precision-policy-应沿误差传播路径分区)（约 1805–1807 行）：已有算子误差、master weight 量化格点的反复越界、达到同 loss 所需步数三层，且有有界吸附与 BF16 回退。TetraJet 的视觉训练历史对照保留，但 Q-EMA/Q-Ramping 不承担额外知识节点。

- **WorldModelBench**：`MULTIMODAL-WORLD-MODELS` [Ch25 World Model 评测](../../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#world-model-评测要分离三种结论)已明写画面相似不能替代真实状态/策略/控制。Ch66 已有物理分项评价；不设第二 owner。最多附 350 prompts × 14 模型的早期对照，不重写。
- **BrowserGym v4**：`PLATFORM-EVALUATION-SYSTEM` Ch66 已区分环境不可运行、预算不能执行和实际任务失败；只补可审计历史出处，不重写。v3 已有预算跳项，不能将其说成 v4 贡献。
- **Fiddler v2**：`INFER-GPU-MEMORY` [Ch54 模型大于内存](../../../../../books/part-05-inference-system/54-gpu-memory.md#模型大于内存时storage-成为显式权重层级)已明确按 token 负载和 CPU/GPU 成本做 placement，并记两侧完成时间最大值。v2 局部比较、CPU kernel 与新增 beam 属限定实证，未建立更强通用规则；仅报告，避免把 v1 先有机制算 v2。
- **Emergent Misalignment v3**：`TRAIN-SFT` [Ch29 窄域适配的行为外溢段](../../../../../books/part-04-training-system/29-sft.md#L1825)已说明目标域改善不能证域外对齐。只建议在既有段末作为引用限定「提示词近似匹配的对照可触发独立回归，不能把唯一必要原因写成已隔离」。如果不需引用该历史案，无需改书。
- **Misleading Visualizations**：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Clean Twin](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的输入扰动必须保留-clean-twin)已明确同样本的表示扰动要保 clean twin；若读者需要一个非 judge 的视觉例子，可补一句「图转表另验表恢复，对照同题同数据双表示而不是用 ChartQA 均分代签稳健」，只支持 [v1 Fig. 3–4、§3](https://arxiv.org/html/2502.20503v1) 局部结果。先留作实证，不要求扩段。
- **ImageNet T2I**：`TRAIN-DATA` [Ch27 Typed Lineage](../../../../../books/part-04-training-system/27-data.md#从-sample-dedup-到-typed-lineage-graph)已有源样本与派生监督身份；现阶段仅报告，若补可用同小图集的受控消融作为例子区分「源图、派生条件、预训练标注器」三个成本/知识来源，不写小型训练语料可普遍取代大规模。
