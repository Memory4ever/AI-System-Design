# 2023-07-19：Books 写后独立回执

复核者：主协调（非两处写入者）。与 [写前限定](BOOKS_PRE_INDEPENDENT.md) 比对，已逐段顺读新增正文和前后过渡；两处写后通过，窄写入权释放。日级验收另计。

- [Ch30 QST 后、Rank 前](../../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，实际 SHA-256 `cb6338f125500fb93305194023ef55e15739fcebe78905bd23ce7fe6a9c33b13`。先接已有 QLoRA/QST，明确未压缩的冻结底座上训练 adapter，而非全参数更新；兼容时将任务 adapter 用作初始化。SQuAD 两指标异向和非结构剪枝 BoolQ 蒸馏反例对应 CPET v1 Tables 3–4，训练与部署恢复的预算分列。不改变下节 rank/target 的责任。
- [Ch49 工作划分引入后](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#保留读取语义再改变布局与工作划分)，实际 SHA-256 `053edce43870c75761774f62c0857e21f19680cc170c5b2e637719f87d5d3ae6`。先承接前向出行与块内统计，继以 v1 Algorithm 2 的列块 (dS_{ij}K_j) 共同产生同一行 (dQ)；跨 block atomic add 仅约束此布局，既不扩成所有梯度，也没有分配论文端到端加速。其后的相对位置唯一写者是不同依赖下的另一选择，未被本段覆盖或改义。

两处均保留确版引用和唯一 Source Family 标记。未验实现复现、硬件性能或故障安全。
