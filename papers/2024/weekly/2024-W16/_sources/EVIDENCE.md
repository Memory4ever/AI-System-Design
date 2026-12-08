# 2024-W16：来源边界和定点证据

本周材料窗 2024-04-14～04-20 BJT（UTC 半开 `[2024-04-13T16:00:00Z, 2024-04-20T16:00:00Z)`），04-21 汇编。逐份确认 [04-15 至 04-21 的七份 Daily](../../_sources/DAILY_REUSE.md#2024-w16)标题、前一自然日窗口、完成及 §6 通过。只定点复用相关 Daily 的证据、Books 和触发，不重抓日源。

## 日期与双时钟

| 材料 | 官方发布 | PyPI 首件（UTC） | 北京归属 |
| --- | --- | --- | --- |
| [DeepSpeed v0.14.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.1) | Release `released this` 的 `relative-time=2024-04-15T19:51:26Z` | `2024-04-15T19:52:37.790434Z` | 04-16 |
| [OLMo 1.7–7B](https://allenai.org/blog/olmo-1-7-7b-a-24-point-improvement-on-mmlu-92b43f7d269d) | Ai2 官文署日 April 17, 2024，仅作该公开说明的日期 | 不适用 | 04-17 |
| [Ray 2.11.0](https://github.com/ray-project/ray/releases/tag/ray-2.11.0) | `2024-04-17T23:31:04Z` | `2024-04-17T21:01:45.760885Z` | 04-18 |
| [Transformers v4.40.0](https://github.com/huggingface/transformers/releases/tag/v4.40.0) | `2024-04-18T14:01:56Z` | `2024-04-18T13:59:33.427708Z` | 04-18 |
| [Megatron Core 0.6.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.6.0) | Release `released this` 的 `relative-time=2024-04-19T23:46:30Z`，与共享 A 首轮回执一致 | `2024-04-19T23:50:11.237825Z` | 04-20 |

Ray、Transformers 时钟取自 [GitHub B 4 月原件账](../../_sources/RELEASES_B.md#2024-04)，包取自 [PyPI W16](../../_sources/PYPI.md#2024-w16)。[A 源正式对象恢复表](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)核对成功的九页正式 Release，W16 只含 DeepSpeed v0.14.1（ID `151242398`）和 Megatron Core 0.6.0（ID `152021295`），与上表原时钟一致。DeepSpeed [0.14.2](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.14.2)北京时间 04-24、Megatron [Core 0.7.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.7.0)北京时间 06-06，保作窗后近邻。只结算正式对象，不据此闭合裸 tag 或其他分发渠道。

## 代表性去重、排除和隔离

- [04-18 Daily](../../../04/18/README.md#2-来源覆盖)已核 04-17 Mixtral 8×22B 公告、base 配置和 API 接入；不是本次新增材料。专家总数、激活专家数和驻留成本分开看，不凭新规模改写 MoE 原理。[04-19 Daily](../../../04/19/README.md#introducing-meta-llama-3)已审 Llama 3 的 8B/70B 权重与模型卡；4.40 的模型注册不产生第二次首发。[04-16 Daily](../../../04/16/README.md#2-来源覆盖)的 Idefics2 作者博客和已见候选也不因 Transformers 集成重列。
- Ai2 04-15 的 Dolma ODC-BY 是数据许可/资产事件，与 04-17 的模型训练证据分账；不把许可变更作为新训练法。OLMo 1.7 官文首要比较为两阶段配方的联合变化，不用同期 HF OLMo 架构接入反证或支持任一变量的因果。
- Megatron Core 0.5.0 已列 distributed checkpointing，不用 0.6.0 的新后端重报整个机制。0.6.0 的 Mixtral Hopper BF16 吞吐条目只作作者版本比较，不归因于 checkpoint backend。Ray 2.11 的 HPU/Trainium 实验支持、警告文案和单例依赖更新不并入 Serve 配置归属主张。
- Transformers 4.40.0 有多个架构注册；本周只按版本差分评估 Flax Llama 的 K/V 形状和 SDPA 的遮罩消费者，不把注册写成新模型家族。同版 slow Llama tokenizer 在 `convert_tokens_to_string` 确有首 token／special-token 边界的兼容差额，只保发布附注，不外推所有 tokenizer、所有空格或首次引入 GQA。
- [04-21 Daily](../../../04/21/README.md#5-缺口与下一步)已隔离 04-20 Instruction Hierarchy 官摘与后来 04-23 全文，不把窗外证据回填，也不提供操作性安全内容。未合入的 Llama 3 MPS 提案不等已交付平台支持；同日报 llama.cpp 的 OLMo 相关主线记录只按实际切片处置，与 Ai2 的训练配方不是同一主张。
