# W35 受影响路径与局部准入

## FlashInfer 多层计划

主协调先于落稿独立实读 [v0.1.6 cascade.py](https://github.com/flashinfer-ai/flashinfer/blob/v0.1.6/python/flashinfer/cascade.py#L373-L441) L388/L397/L441，准入每层计划和末层 causal。L388 每层创建自己的 plan，消费该层的页描述；L397 只有末层采用调用者传入的 causal，前层显式非 causal。L441 邻近 `run` 按相同分页 KV 容器运行多个 wrapper 后合成输出/LSE。边界是有合适状态与可见区间的这些层；不从共同容器推出任意 mask、共享比例或无额外计算/归并费。旧调用仍存在的事实仅作版本反侧。建议标准 2+2+2=6，Ch47 已解释页身份与物理容器，不写 Books。

## KServe RC ready 过滤

[08-27 正式 RC](https://github.com/kserve/kserve/releases/tag/v0.14.0-rc0)只是 RC；首包归 09-01，不能给 08-27 生产可用性背书。[#3275](https://github.com/kserve/kserve/pull/3275.diff)与[确版 model_server.py L277–293](https://github.com/kserve/kserve/blob/v0.14.0-rc0/python/kserve/kserve/model_server.py#L277-L293)只把 ready 模型登记；非空请求且无 ready 时才报错，空模型列表路径不等价，登记其中一个不证明名单全 ready。现有 Ch61 已分服务端口、实例/权重和接流量资格。建议同家族重要修订、受影响深入、不重评分；尚待独立准入，未写。

## SGLang post1 两个分责

- **取消请求，不是取消证明。** 08-28 [0.2.14.post1 包](https://pypi.org/project/sglang/0.2.14.post1/)与固定 tag 分开记录。[#1222](https://github.com/sgl-project/sglang/pull/1222.diff)与[确版 adapter L382–442](https://github.com/sgl-project/sglang/blob/v0.2.14.post1/python/sglang/srt/openai_api/adapter.py#L382-L442)只接受 validating/in_progress 的已有作业取消，先置 cancelling、串行读取原 JSONL 的 custom ID 并逐项发送。确版 [`abort_request`](https://github.com/sgl-project/sglang/blob/v0.2.14.post1/python/sglang/srt/managers/tokenizer_manager.py#L510-L515)对未登记 ID 直接返回，对已登记的删除本地状态再发消息；adapter 在循环后标 cancelled，没有等 GPU worker 确认。不能用该状态证明运行已停止、费用为零、已有输出回滚或取消幂等。建议 2+1+2=5，标准；不以这个局部实现重写批调度或 workflow。
- **CUDA Graph 边界移动。** [#1242](https://github.com/sgl-project/sglang/pull/1242.diff)将 sampler 调用从 model runner 移到调用者；确版 [tp_worker.py L673–681](https://github.com/sgl-project/sglang/blob/v0.2.14.post1/python/sglang/srt/managers/tp_worker.py#L673-L681)在 decode 先拿 logits，再做 `batch.sample` 并更新 penalty；model runner replay guard 删除 `not has_bias()`，不是“有 penalty 就必退 eager”，也不证明 CUDA Graph 覆盖 sampler、全 shape 或实测收益。建议只采确版执行边界，等待独立校准，不先记性能事件。
- **post2 不抬高。** [#1252](https://github.com/sgl-project/sglang/pull/1252.diff)把 Qwen2 MoE 的 checkpoint 专家 mapping 改用 `FusedMoE.make_expert_params_mapping`，向 loader 传变换后的 `name` 而非旧 `weight_name`，仍带原 `shard_id`/expert 标识；没有由此建立任意权重格式兼容或新 MoE 路由依据，只作版本筛选证据。Ray 2.35.0 的仪表盘资源著录与 Train hardware stats 单独登记，不作为调度候选。
