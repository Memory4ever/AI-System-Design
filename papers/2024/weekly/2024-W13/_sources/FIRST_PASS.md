# W13 工程版本与接口差分

## vLLM v0.4.0：A 恢复后新确认的周内正式对象

- [官方 Release](https://github.com/vllm-project/vllm/releases/tag/v0.4.0) 的正式时钟 `2024-03-30T01:54:27Z` 归 W13；03-31 包上传归 W14 的分发，不把工程机制重报或移动既有候选，`.post1` 是另一发行版。Release 的自动前缀缓存是显式开关，不能把该项目曾有 block paging 推成每版均已开启跨请求复用。
- 固定 [v0.4.0 Sequence `hash_of_block`](https://github.com/vllm-project/vllm/blob/v0.4.0/vllm/sequence.py) 对 block 的键取序列开头到该 block 尾的 token tuple 及 LoRA ID；不是只比较当前块或按文本相似度匹配。固定 [Block Manager V1 `get_all_computed_blocks`](https://github.com/vllm-project/vllm/blob/v0.4.0/vllm/core/block_manager_v1.py) 查连续 `computed` 前缀并排除末块，worker [`_prepare_prompt`](https://github.com/vllm-project/vllm/blob/v0.4.0/vllm/worker/model_runner.py) 用这些物理块 ID 及数量切掉成功匹配的 query 前缀，仍构造后缀输入及真实位置，不声称跳过最后预测或所有 prefill。该 runner 在当期对 sliding window 不走此命中分支，并拒绝 chunked prefill 组合；[当期 `BlockSpaceManagerV2.__init__`](https://github.com/vllm-project/vllm/blob/v0.4.0/vllm/core/block_manager_v2.py) 尚不接受 prefix caching，绝不是当下两个引擎世代的接口承诺。
- [确版 Scheduler `schedule()`](https://github.com/vllm-project/vllm/blob/v0.4.0/vllm/core/scheduler.py) 在构造本轮元数据后调用 `mark_blocks_as_computed()`，前提是模型失败时不在实例内重试。版本、LoRA 身份、已算及消费者位置是不同检查，不以历史实现推出如今故障行为或数值收益。作者首批为待核，后续非作者准入与 Ch45、Ch47、Ch50 的 owner 处置见 [周报 §4 和 §6](../README.md#6-复核)。

北京时间 2024-03-24～03-30，汇编日 03-31。[七份已验 Daily](../../_sources/DAILY_REUSE.md#2024-w13)及[实际触发记录](../../_sources/DAILY_TRIGGERS.md)是复用入口。下列是具名原件及作者侧初判，不是独立准入或报告完成。

| 材料 | 日期与技术差分 | 当前边界 |
| --- | --- | --- |
| [PyTorch v2.2.2](https://github.com/pytorch/pytorch/releases/tag/v2.2.2) | Official Release 显示 03-27 22:27 UTC，BJT 03-28；[PyPI 首件](../../_sources/PYPI.md#2024-w13) 03-27T21:06:18.921769Z 同日。[#120837](https://github.com/pytorch/pytorch/pull/120837.diff) 删除了 FULL_STATE_DICT 与 mesh 并存时的通用拒绝/警告以及有 parent mesh 的显式检查，同时修改权重与 optimizer state 两条选择 DTensor 的入口。 | 拟 2+2+2=6、受影响兼容域深入。删除 guard 只是 release 给出的进入资格，不证明 FSDP+TP 所有拓扑下能生成单一全局状态，也不证明恢复兼容。需以确版消费和实际单元测试范围核 full、sharded、rank0 所有权，不能把原有 guard 删掉说成完成证明。Inductor 在某些不支持平台显式报错先留兼容边界，非新 compiler。 |
| [Transformers v4.39.2](https://github.com/huggingface/transformers/releases/tag/v4.39.2) | [正式 UTC](../../_sources/RELEASES_B.md#2024-03) 03-28T17:36:27Z，BJT 03-29；包首件同日。[#29797](https://github.com/huggingface/transformers/pull/29797.diff) 仅在 Llama slow→fast converter 的 vocab 与 special-token 入口从原 tokenizer 取 id 0/1/2 的文字，而不是写死默认文本。 | 拟 2+2+2=6、兼容性受影响深入。上游 LLaVA 回归分别列两个期望 token 序列，special token 邻接的空白不完全一致，不能宣称所有 token IDs 或 round-trip 逐位相等。先查七日同族、确版 converter、测试反侧及 Ch11/Ch59 已有契约，普通导入兼容不另立家族。 |
| [Mistral 托管 JSON mode](https://docs.mistral.ai/resources/release-notes/2024-03-28-json-mode-available-for-all-models) | 03-28 官档把已存在的 JSON object 格式从 Small/Large 扩到当时 La Plateforme 的托管模型。 | 暂作 W09 的接口覆盖增量。旧机制不重计；JSON 语法、业务 schema、tool calling、执行权限不是同一功能。公告不证明重写约束引擎，也不从现行版本回补当时模型清单。 |

其余周频来源按实际目录、正式列表及版本作有界检查。[GitHub A 的原公开 API](../../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)恢复后本窗只有 v2.2.2 与 v0.4.0 两项正式对象；报告 §2 分开检查 B 和 PyPI。日报书稿按原回执复用，不更新候选日期、不新增日报。
